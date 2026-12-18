#!/usr/bin/env python3
"""12Q + Adjustment Post-Market Analysis — standalone script for auto-trading review.

Dependencies: stdlib + PyYAML + psycopg2. Usage: python post_market_review.py [options]
Also importable: from post_market_review import run_review
"""

from __future__ import annotations

import argparse, json, math, os, sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Sequence

try:
    import psycopg2
    import psycopg2.extras
except ImportError:
    psycopg2 = None  # type: ignore[assignment]

try:
    import yaml
except ImportError:
    yaml = None  # type: ignore[assignment]

# --- Value objects ---


@dataclass(frozen=True)
class Finding:
    level: str  # "info" | "warning" | "critical"
    message: str


@dataclass(frozen=True)
class Table:
    headers: list[str]
    rows: list[list[str]]
    caption: str = ""


@dataclass(frozen=True)
class QResult:
    question_id: str
    title: str
    title_kr: str
    dimension: str  # "Screening" | "Execution" | "Risk" | "Health"
    findings: list[Finding] = field(default_factory=list)
    tables: list[Table] = field(default_factory=list)
    action_items: list[str] = field(default_factory=list)


# --- Safe helpers ---


def _sf(v: Any, d: float = 0.0) -> float:
    """Safe float conversion."""
    if v is None:
        return d
    try:
        return float(v)
    except (ValueError, TypeError):
        return d


def _pct(v: float, n: int = 2) -> str:
    return f"{v:.{n}f}%"


def _fmt(v: float, n: int = 2) -> str:
    return f"{v:,.{n}f}"


def _jlist(raw: str | None) -> list[str]:
    if not raw:
        return []
    try:
        r = json.loads(raw)
        return r if isinstance(r, list) else []
    except (json.JSONDecodeError, TypeError):
        return []


def _tname(conn: Any, t: str) -> str:
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT name FROM tickers WHERE code=%s", (t,))
            r = cur.fetchone()
        return r[0] if r else t
    except Exception:
        return t


# --- DB helper: execute query and return rows ---


def _query(conn: Any, sql: str, params: tuple | list = ()) -> list[tuple]:
    """Execute a query and return all rows as list of tuples."""
    with conn.cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchall()


def _query_one(conn: Any, sql: str, params: tuple | list = ()) -> tuple | None:
    """Execute a query and return a single row."""
    with conn.cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchone()


# --- Indicator calculations (pure functions) ---


def calc_sma(c: Sequence[float], p: int) -> float | None:
    return sum(c[-p:]) / p if len(c) >= p else None


def calc_ema(closes: list[float], period: int) -> float | None:
    if len(closes) < period:
        return None
    # Seed with SMA of first `period` values
    ema = sum(closes[:period]) / period
    mult = 2.0 / (period + 1)
    for c in closes[period:]:
        ema = c * mult + ema * (1 - mult)
    return ema


def calc_rsi(closes: list[float], period: int = 14) -> float | None:
    if len(closes) < period + 1:
        return None
    deltas = [closes[i] - closes[i - 1] for i in range(1, len(closes))]
    gains = [max(d, 0) for d in deltas]
    losses = [abs(min(d, 0)) for d in deltas]
    # Wilder's smoothing: initial = simple average, then EMA
    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period
    for i in range(period, len(gains)):
        avg_gain = (avg_gain * (period - 1) + gains[i]) / period
        avg_loss = (avg_loss * (period - 1) + losses[i]) / period
    if avg_loss == 0:
        return 100.0
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def calc_atr(
    h: Sequence[float], lo: Sequence[float], c: Sequence[float], p: int = 14
) -> float | None:
    if len(h) < p + 1:
        return None
    trs = [
        max(h[i] - lo[i], abs(h[i] - c[i - 1]), abs(lo[i] - c[i - 1]))
        for i in range(1, len(h))
    ]
    return sum(trs[-p:]) / p if len(trs) >= p else None


def calc_vol_sma(v: Sequence[float], p: int) -> float | None:
    return sum(v[-p:]) / p if len(v) >= p else None


def calc_highest(h: Sequence[float], p: int) -> float | None:
    return max(h[-p:]) if len(h) >= p else None


def calc_change_nd(c: Sequence[float], n: int) -> float | None:
    if len(c) < n + 1 or c[-(n + 1)] == 0:
        return None
    return ((c[-1] - c[-(n + 1)]) / c[-(n + 1)]) * 100


# --- Condition evaluator for Q2 ---


def _resolve(
    name: str, ind: dict[str, float | None], bar: dict[str, float]
) -> float | None:
    if name in ("close", "open", "high", "low", "volume"):
        return bar.get(name)
    return ind.get(name)


def evaluate_condition(
    cond: dict[str, Any], ind: dict[str, float | None], bar: dict[str, float]
) -> tuple[bool, float | None, float | None]:
    """Evaluate a single screener condition. Returns (passed, actual, threshold)."""
    _SKIP = {
        "candle_pattern",
        "pullback_breakout",
        "orb",
        "trendmeter",
        "scoring",
        "market_structure",
    }
    if cond.get("type") in _SKIP:
        return (True, None, None)
    iname, op, raw = cond.get("indicator", ""), cond.get("op", ""), cond.get("value")
    actual = _resolve(iname, ind, bar)
    if actual is None:
        return (False, None, None)
    th: float | None = None
    if isinstance(raw, str):
        th = _resolve(raw, ind, bar)
    elif isinstance(raw, (int, float)):
        th = float(raw)
    elif isinstance(raw, list) and len(raw) == 2:
        lo, hi = float(raw[0]), float(raw[1])
        if op == "in_range":
            return (lo <= actual <= hi, actual, None)
        if op == "not_in_range":
            return (actual < lo or actual > hi, actual, None)
    if th is None and op not in ("in_range", "not_in_range"):
        return (False, actual, None)
    ops = {
        "gt": actual > th,
        "gte": actual >= th,
        "lt": actual < th,
        "lte": actual <= th,
        "eq": actual == th,
    }  # type: ignore[operator]
    if op in ops:
        return (ops[op], actual, th)
    if op == "gte_pct_of":
        eff = th * float(cond.get("pct", 100)) / 100  # type: ignore[operator]
        return (actual >= eff, actual, eff)
    if op == "gte_mult":
        eff = th * float(cond.get("mult", 1))  # type: ignore[operator]
        return (actual >= eff, actual, eff)
    return (True, actual, th)


def compute_indicators(bars: list[dict[str, float]]) -> dict[str, float | None]:
    """Compute all standard indicators from daily bars (oldest first)."""
    cl = [b["close"] for b in bars]
    hi = [b["high"] for b in bars]
    lo = [b["low"] for b in bars]
    vo = [b["volume"] for b in bars]
    ind: dict[str, float | None] = {}
    for p in (5, 10, 20, 50, 200):
        ind[f"SMA_{p}"] = calc_sma(cl, p)
    for p in (5, 10, 20, 50):
        ind[f"EMA_{p}"] = calc_ema(cl, p)
    ind["RSI_14"] = calc_rsi(cl, 14)
    ind["ATR_14"] = calc_atr(hi, lo, cl, 14)
    for p in (20, 50):
        ind[f"VOL_SMA_{p}"] = calc_vol_sma(vo, p)
    for p in (20, 50):
        vol_sma = calc_vol_sma(vo, p)
        if vol_sma and vol_sma > 0:
            ind[f"VOL_RATIO_{p}"] = vo[-1] / vol_sma
    for p in (20, 50):
        ind[f"HIGHEST_HIGH_{p}"] = calc_highest(hi, p)
    for p in (20, 50):
        ind[f"HIGHEST_HIGH_{p}_PREV"] = max(hi[-(p + 1) : -1]) if len(hi) > p else None
    ind["CHANGE_5D"] = calc_change_nd(cl, 5)
    ind["CHANGE_20D"] = calc_change_nd(cl, 20)
    atr = ind.get("ATR_14")
    ind["ATR_14_PCT"] = (atr / cl[-1]) * 100 if atr and cl and cl[-1] != 0 else None
    ind["bar_count"] = float(len(bars))
    return ind


# --- DB query helpers ---


def _daily_bars(
    conn: Any, sym: str, end: str, limit: int = 260
) -> list[dict[str, float]]:
    rows = _query(
        conn,
        "SELECT date,open,high,low,close,volume FROM daily_bars WHERE symbol=%s AND date<=%s ORDER BY date DESC LIMIT %s",
        (sym, end, limit),
    )
    return [
        {
            "date_str": str(r[0]),
            "open": _sf(r[1]),
            "high": _sf(r[2]),
            "low": _sf(r[3]),
            "close": _sf(r[4]),
            "volume": _sf(r[5]),
        }
        for r in reversed(rows)
    ]


def _top_movers(conn: Any, dt: str, n: int) -> list[dict[str, Any]]:
    rows = _query(
        conn,
        "SELECT symbol,open,high,low,close,volume FROM daily_bars WHERE date=%s ORDER BY close/NULLIF(open,0) DESC LIMIT %s",
        (dt, n * 3),
    )
    ms = []
    for r in rows:
        o, c = _sf(r[1]), _sf(r[4])
        if o == 0:
            continue
        ms.append(
            {
                "symbol": r[0],
                "open": o,
                "high": _sf(r[2]),
                "low": _sf(r[3]),
                "close": c,
                "volume": _sf(r[5]),
                "change_pct": (c - o) / o * 100,
            }
        )
    ms.sort(key=lambda x: x["change_pct"], reverse=True)
    return ms[:n]


def _screener_tickers(
    conn: Any, dt: str, strat: str | None = None
) -> set[str]:
    q = "SELECT tickers_found FROM screener_runs WHERE ran_at::date=%s"
    p: list[Any] = [dt]
    if strat:
        q += " AND screener_name=%s"
        p.append(strat)
    tks: set[str] = set()
    for r in _query(conn, q, p):
        tks.update(_jlist(r[0]))
    return tks


_TRADE_COLS = "trade_id,signal_id,strategy,ticker,side,entry_price,exit_price,quantity,stop_price,target_price,signal_price,slippage,entered_at,exited_at,exit_reason,pnl,pnl_pct".split(
    ","
)


def _trades(
    conn: Any, dt: str, strat: str | None = None
) -> list[dict[str, Any]]:
    q = f"SELECT {','.join(_TRADE_COLS)} FROM trades WHERE entered_at::date=%s"
    p: list[Any] = [dt]
    if strat:
        q += " AND strategy=%s"
        p.append(strat)
    return [dict(zip(_TRADE_COLS, r)) for r in _query(conn, q, p)]


_SIG_COLS = "signal_id,received_at,type,action,ticker,ticker_name,strategy,price,route_action,route_reason".split(
    ","
)


def _signals(
    conn: Any, dt: str, strat: str | None = None
) -> list[dict[str, Any]]:
    q = f"SELECT {','.join(_SIG_COLS)} FROM signals WHERE received_at::date=%s"
    p: list[Any] = [dt]
    if strat:
        q += " AND strategy=%s"
        p.append(strat)
    return [dict(zip(_SIG_COLS, r)) for r in _query(conn, q, p)]


_POS_COLS = "strategy,ticker,ticker_name,side,entry_price,quantity,stop_price,target_price,entered_at,is_open,closed_at".split(
    ","
)


def _positions(
    conn: Any, dt: str, strat: str | None = None
) -> list[dict[str, Any]]:
    q = f"SELECT {','.join(_POS_COLS)} FROM positions WHERE entered_at::date<=%s AND (is_open=true OR closed_at::date>=%s)"
    p: list[Any] = [dt, dt]
    if strat:
        q += " AND strategy=%s"
        p.append(strat)
    return [dict(zip(_POS_COLS, r)) for r in _query(conn, q, p)]


def _mae_mfe(
    conn: Any, tk: str, ent_at: str | None, ext_at: str | None, ep: float
) -> tuple[float, float]:
    if not ent_at or ep == 0:
        return (0.0, 0.0)
    q = "SELECT low,high FROM minute_bars WHERE symbol=%s AND datetime>=%s"
    p: list[Any] = [tk, ent_at]
    if ext_at:
        q += " AND datetime<=%s"
        p.append(ext_at)
    rows = _query(conn, q, p)
    if not rows:
        return (0.0, 0.0)
    lo = min(_sf(r[0], ep) for r in rows)
    hi = max(_sf(r[1], ep) for r in rows)
    return ((lo - ep) / ep * 100, (hi - ep) / ep * 100)


def _load_screener_conds(
    cfg_path: str | None, strat: str | None
) -> list[dict[str, Any]]:
    if not cfg_path or yaml is None:
        return []
    p = Path(cfg_path)
    if not p.exists():
        return []
    with open(p) as f:
        cfg = yaml.safe_load(f)
    strategies = cfg.get("strategies", {})
    if strat:
        s = strategies.get(strat, {})
        return list(s.get("screener", {}).get("conditions", []))
    # When no specific strategy, collect conditions from ALL enabled strategies
    all_conds: list[dict[str, Any]] = []
    seen: set[str] = set()
    for name, s in strategies.items():
        if not s.get("enabled", False):
            continue
        for c in s.get("screener", {}).get("conditions", []):
            key = json.dumps(c, sort_keys=True)
            if key not in seen:
                seen.add(key)
                all_conds.append(c)
    return all_conds


# --- 12Q analysis functions ---


def q1_screener_quality(
    conn: Any, dt: str, strat: str | None = None
) -> QResult:
    stks = _screener_tickers(conn, dt, strat)
    tds = _trades(conn, dt, strat)
    traded = {t["ticker"] for t in tds}
    if not stks:
        return QResult(
            "Q1",
            "Screener Quality",
            "스크리닝 정확도",
            "Screening",
            findings=[Finding("info", "스크리너 실행 기록 없음")],
        )
    hit = stks & traded
    hr = len(hit) / len(stks) * 100 if stks else 0
    sigs = _signals(conn, dt, strat)
    rej = {
        s["ticker"]: s.get("route_reason", "?")
        for s in sigs
        if s["route_action"] == "reject"
    }
    rows = [[t, _tname(conn, t), rej.get(t, "-")] for t in sorted(stks - traded)]
    findings = [
        Finding("info", f"스크리닝: {len(stks)}개"),
        Finding("info", f"매매: {len(traded)}개"),
        Finding("info", f"Hit Rate: {_pct(hr)}"),
    ]
    tables = (
        [Table(["종목코드", "종목명", "미매매 사유"], rows, "스크리닝 통과 → 미매매")]
        if rows
        else []
    )
    acts = (
        ["스크리너 조건 완화 검토 (Hit Rate < 15%)"]
        if hr < 15 and len(stks) > 5
        else []
    )
    return QResult(
        "Q1", "Screener Quality", "스크리닝 정확도", "Screening", findings, tables, acts
    )


def q2_missed_opportunities(
    conn: Any,
    cfg: str | None,
    dt: str,
    strat: str | None,
    top_n: int = 20,
) -> QResult:
    movers = _top_movers(conn, dt, top_n * 2)
    if not movers:
        return QResult(
            "Q2",
            "Missed Opportunities",
            "놓친 기회",
            "Screening",
            findings=[Finding("info", f"{dt} 일봉 데이터 없음 (휴장?)")],
        )
    stks = _screener_tickers(conn, dt, strat)
    missed = [m for m in movers if m["symbol"] not in stks][:top_n]
    if not missed:
        return QResult(
            "Q2",
            "Missed Opportunities",
            "놓친 기회",
            "Screening",
            findings=[Finding("info", "Top movers 모두 스크리너에 포함됨")],
        )
    conds = _load_screener_conds(cfg, strat)
    rows: list[list[str]] = []
    freq: dict[str, int] = {}
    for rank, m in enumerate(missed, 1):
        sym, name = m["symbol"], _tname(conn, m["symbol"])
        bars = _daily_bars(conn, sym, dt, 260)
        if len(bars) < 2:
            rows.append(
                [
                    str(rank),
                    sym,
                    name,
                    _pct(m["change_pct"]),
                    "데이터 부족",
                    "-",
                    "-",
                    "-",
                ]
            )
            continue
        ind = compute_indicators(bars)
        failed = []
        for c in conds:
            ok, act, th = evaluate_condition(c, ind, bars[-1])
            if not ok and act is not None:
                lbl = f"{c.get('indicator', c.get('type', '?'))} {c.get('op', '')}"
                diff = _pct((act - th) / abs(th) * 100) if th and th != 0 else ""
                failed.append(lbl)
                freq[lbl] = freq.get(lbl, 0) + 1
                rows.append(
                    [
                        str(rank),
                        sym,
                        name,
                        _pct(m["change_pct"]),
                        lbl,
                        _fmt(act),
                        _fmt(th) if th else "-",
                        diff,
                    ]
                )
        if not failed:
            rows.append(
                [
                    str(rank),
                    sym,
                    name,
                    _pct(m["change_pct"]),
                    "조건 모두 통과 (스크리너 미실행?)",
                    "-",
                    "-",
                    "-",
                ]
            )
    tables = [
        Table(
            [
                "순위",
                "종목코드",
                "종목명",
                "상승률",
                "탈락 조건",
                "실제값",
                "기준값",
                "차이",
            ],
            rows,
            f"놓친 기회 Top {len(missed)}",
        )
    ]
    if freq:
        fr = sorted(freq.items(), key=lambda x: x[1], reverse=True)
        tables.append(
            Table(
                ["조건", "탈락 횟수"], [[c, str(n)] for c, n in fr], "조건별 탈락 빈도"
            )
        )
    acts = []
    if freq:
        top = max(freq.items(), key=lambda x: x[1])
        if top[1] >= 3:
            acts.append(f"'{top[0]}' 조건 완화 검토 (탈락 {top[1]}회)")
    return QResult(
        "Q2",
        "Missed Opportunities",
        "놓친 기회",
        "Screening",
        [Finding("info", f"Top movers 중 스크리너 미포함: {len(missed)}개")],
        tables,
        acts,
    )


def q3_entry_timing(
    conn: Any, dt: str, strat: str | None = None
) -> QResult:
    tds = _trades(conn, dt, strat)
    if not tds:
        return QResult(
            "Q3",
            "Entry Timing",
            "진입 타이밍",
            "Execution",
            [Finding("info", "매매 없음")],
        )
    rows: list[list[str]] = []
    for t in tds:
        tk, ep, nm = t["ticker"], _sf(t["entry_price"]), _tname(conn, t["ticker"])
        db = _query_one(
            conn,
            "SELECT high,low FROM daily_bars WHERE symbol=%s AND date=%s", (tk, dt)
        )
        if not db:
            rows.append([t["strategy"], tk, nm, _fmt(ep), "-", "-", "-", "-", "-"])
            continue
        dh, dl = _sf(db[0]), _sf(db[1])
        rng = dh - dl
        es = (dh - ep) / rng * 100 if rng > 0 else 50.0
        mae, mfe = _mae_mfe(conn, tk, str(t["entered_at"]), str(t.get("exited_at")) if t.get("exited_at") else None, ep)
        rows.append(
            [
                t["strategy"],
                tk,
                nm,
                _fmt(ep),
                _fmt(dl),
                _fmt(dh),
                _pct(es),
                _pct(mae),
                _pct(mfe),
            ]
        )
    return QResult(
        "Q3",
        "Entry Timing",
        "진입 타이밍",
        "Execution",
        tables=[
            Table(
                [
                    "전략",
                    "종목코드",
                    "종목명",
                    "진입가",
                    "당일 저가",
                    "당일 고가",
                    "Entry Score",
                    "MAE",
                    "MFE",
                ],
                rows,
                "진입 타이밍 (Entry Score: 100=저가매수, 0=고가매수)",
            )
        ],
    )


def q4_better_entry(
    conn: Any, dt: str, strat: str | None = None
) -> QResult:
    tds = _trades(conn, dt, strat)
    if not tds:
        return QResult(
            "Q4",
            "Better Entry",
            "더 좋은 진입",
            "Execution",
            [Finding("info", "매매 없음")],
        )
    rows: list[list[str]] = []
    for t in tds:
        ep = _sf(t["entry_price"])
        if ep == 0:
            continue
        tk, nm = t["ticker"], _tname(conn, t["ticker"])
        q = "SELECT MIN(low) FROM minute_bars WHERE symbol=%s AND datetime>=%s"
        p: list[Any] = [tk, t["entered_at"]]
        if t.get("exited_at"):
            q += " AND datetime<=%s"
            p.append(t["exited_at"])
        r = _query_one(conn, q, p)
        be = _sf(r[0], ep) if r and r[0] else ep
        imp = (ep - be) / ep * 100
        rows.append([t["strategy"], tk, nm, _fmt(ep), _fmt(be), _pct(imp)])
    return QResult(
        "Q4",
        "Better Entry",
        "더 좋은 진입",
        "Execution",
        tables=[
            Table(
                [
                    "전략",
                    "종목코드",
                    "종목명",
                    "실제 진입가",
                    "최적 진입가",
                    "개선 가능",
                ],
                rows,
                "진입가 개선 여지",
            )
        ],
    )


def q5_exit_quality(
    conn: Any, dt: str, strat: str | None = None
) -> QResult:
    tds = _trades(conn, dt, strat)
    if not tds:
        return QResult(
            "Q5",
            "Exit Quality",
            "청산 품질",
            "Execution",
            [Finding("info", "매매 없음")],
        )
    stats: dict[str, list[float]] = {}
    for t in tds:
        stats.setdefault(t.get("exit_reason") or "unknown", []).append(
            _sf(t.get("pnl_pct"))
        )
    rows = [
        [r, str(len(ps)), _pct(sum(ps) / len(ps))] for r, ps in sorted(stats.items())
    ]
    acts = [
        f"'{r}' 청산 사유 검토 (평균 {_pct(sum(ps) / len(ps))})"
        for r, ps in stats.items()
        if sum(ps) / len(ps) < -3 and len(ps) >= 2
    ]
    return QResult(
        "Q5",
        "Exit Quality",
        "청산 품질",
        "Execution",
        tables=[
            Table(["Exit Reason", "건수", "평균 수익률"], rows, "청산 사유별 성과")
        ],
        action_items=acts,
    )


def q6_better_exit(
    conn: Any, dt: str, strat: str | None = None
) -> QResult:
    tds = _trades(conn, dt, strat)
    if not tds:
        return QResult(
            "Q6",
            "Better Exit",
            "더 좋은 청산",
            "Execution",
            [Finding("info", "매매 없음")],
        )
    rows: list[list[str]] = []
    for t in tds:
        ep, xp = _sf(t["entry_price"]), _sf(t.get("exit_price"))
        if ep == 0:
            continue
        tk, nm = t["ticker"], _tname(conn, t["ticker"])
        q = "SELECT MAX(high) FROM minute_bars WHERE symbol=%s AND datetime>=%s"
        p: list[Any] = [tk, t["entered_at"]]
        if t.get("exited_at"):
            q += " AND datetime<=%s"
            p.append(t["exited_at"])
        r = _query_one(conn, q, p)
        bx = _sf(r[0], xp) if r and r[0] else xp
        pnl = xp - ep if xp else 0
        bpnl = bx - ep
        eff = pnl / bpnl * 100 if bpnl > 0 else 0
        lot = (bx - (xp or ep)) / ep * 100
        rows.append(
            [t["strategy"], tk, nm, _fmt(ep), _fmt(xp), _fmt(bx), _pct(eff), _pct(lot)]
        )
    return QResult(
        "Q6",
        "Better Exit",
        "더 좋은 청산",
        "Execution",
        tables=[
            Table(
                [
                    "전략",
                    "종목코드",
                    "종목명",
                    "진입가",
                    "실제 청산가",
                    "최적 청산가",
                    "Exit Efficiency",
                    "Left on Table",
                ],
                rows,
                "청산 효율 분석",
            )
        ],
    )


def q7_risk_gates(
    conn: Any, dt: str, strat: str | None = None
) -> QResult:
    sigs = _signals(conn, dt, strat)
    rej = [s for s in sigs if s["route_action"] == "reject"]
    if not rej:
        return QResult(
            "Q7",
            "Risk Gate Effectiveness",
            "리스크 게이트 효과",
            "Risk",
            findings=[Finding("info", "거부된 신호 없음")],
        )
    rows: list[list[str]] = []
    false_n = 0
    for s in rej:
        tk = s["ticker"]
        nm = s.get("ticker_name") or _tname(conn, tk)
        b = _query_one(
            conn,
            "SELECT open,close FROM daily_bars WHERE symbol=%s AND date=%s", (tk, dt)
        )
        if b:
            o, c = _sf(b[0]), _sf(b[1])
            dc = (c - o) / o * 100 if o > 0 else 0
            prof = dc > 0
            if prof:
                false_n += 1
        else:
            dc, prof = 0, False
        rows.append(
            [tk, nm, s.get("route_reason", "-"), _pct(dc), "✅" if prof else "❌"]
        )
    fr = false_n / len(rej) * 100 if rej else 0
    findings = [
        Finding("info", f"거부 신호: {len(rej)}건"),
        Finding("warning" if fr > 30 else "info", f"False Rejection Rate: {_pct(fr)}"),
    ]
    acts = [f"리스크 게이트 완화 검토 (False Rejection {_pct(fr)})"] if fr > 30 else []
    return QResult(
        "Q7",
        "Risk Gate Effectiveness",
        "리스크 게이트 효과",
        "Risk",
        findings,
        [
            Table(
                ["종목코드", "종목명", "거부 사유", "당일 변동률", "수익 가능"],
                rows,
                "거부 신호 사후 분석",
            )
        ],
        acts,
    )


def q8_market_regime(
    conn: Any, dt: str, strat: str | None = None
) -> QResult:
    indices = [("069500", "KODEX 200 (KOSPI)"), ("229200", "KODEX KOSDAQ 150")]
    rows: list[list[str]] = []
    regime_lbl = ""
    for code, lbl in indices:
        b = _query_one(
            conn,
            "SELECT open,high,low,close FROM daily_bars WHERE symbol=%s AND date=%s",
            (code, dt),
        )
        if not b:
            rows.append([lbl, "-", "-", "-"])
            continue
        o, c = _sf(b[0]), _sf(b[3])
        ch = (c - o) / o * 100 if o > 0 else 0
        reg = (
            "Trending Up 📈"
            if ch > 1
            else "Trending Down 📉"
            if ch < -1
            else "Ranging ↔️"
            if abs(ch) < 0.5
            else "Mild"
        )
        rows.append([lbl, _pct(ch), reg, _fmt(c)])
        if "KOSPI" in lbl:
            regime_lbl = reg
    tds = _trades(conn, dt, strat)
    sp: dict[str, list[float]] = {}
    for t in tds:
        sp.setdefault(t["strategy"], []).append(_sf(t.get("pnl_pct")))
    tables = [Table(["지수", "변동률", "Regime", "종가"], rows, "시장 환경")]
    if sp:
        tables.append(
            Table(
                ["전략", "매매 수", "평균 수익률"],
                [[s, str(len(ps)), _pct(sum(ps) / len(ps))] for s, ps in sp.items()],
                "전략별 성과 (시장 환경 대비)",
            )
        )
    emoji = (
        "🟢"
        if "Trending Up" in regime_lbl
        else "🔵"
        if "Trending Down" in regime_lbl
        else "🟡"
        if "Mild" in regime_lbl
        else "🔴"
    )
    return QResult(
        "Q8",
        "Market Regime",
        "시장 환경",
        "Risk",
        [Finding("info", f"오늘의 시장: {emoji} {regime_lbl}")],
        tables,
    )


def q9_portfolio_concentration(
    conn: Any, dt: str, cfg: str | None, strat: str | None = None
) -> QResult:
    pos = _positions(conn, dt, strat)
    if not pos:
        return QResult(
            "Q9",
            "Portfolio Concentration",
            "포트폴리오 집중도",
            "Risk",
            findings=[Finding("info", "활성 포지션 없음")],
        )
    sc: dict[str, int] = {}
    all_t: list[str] = []
    for p in pos:
        sc[p["strategy"]] = sc.get(p["strategy"], 0) + 1
        all_t.append(p["ticker"])
    ov = len(all_t) - len(set(all_t))
    findings = [
        Finding("info", f"활성 포지션: {len(pos)}개"),
        Finding("info", f"전략 간 중복: {ov}개"),
    ]
    acts = [f"전략 간 종목 중복 {ov}건 — 집중 리스크 검토"] if ov > 2 else []
    return QResult(
        "Q9",
        "Portfolio Concentration",
        "포트폴리오 집중도",
        "Risk",
        findings,
        [
            Table(
                ["전략", "포지션 수"],
                [[s, str(c)] for s, c in sorted(sc.items())],
                "전략별 포지션 현황",
            )
        ],
        acts,
    )


def q10_execution_quality(
    conn: Any, dt: str, strat: str | None = None
) -> QResult:
    tds = _trades(conn, dt, strat)
    if not tds:
        return QResult(
            "Q10",
            "Execution Quality",
            "주문 집행 품질",
            "Risk",
            [Finding("info", "매매 없음")],
        )
    rows: list[list[str]] = []
    slips: list[float] = []
    for t in tds:
        sp, ep = _sf(t.get("signal_price")), _sf(t["entry_price"])
        sl = ((ep - sp) / sp * 100) if sp > 0 else _sf(t.get("slippage"))
        slips.append(sl)
        nm = _tname(conn, t["ticker"])
        rows.append([t["strategy"], t["ticker"], nm, _fmt(sp), _fmt(ep), _pct(sl)])
    avg = sum(slips) / len(slips) if slips else 0
    findings = [
        Finding("warning" if abs(avg) > 0.3 else "info", f"평균 슬리피지: {_pct(avg)}")
    ]
    tables = [
        Table(
            ["전략", "종목코드", "종목명", "신호가", "체결가", "슬리피지"],
            rows,
            "체결 슬리피지",
        )
    ]
    # Count by status (all time, since pending_orders is cleared daily)
    pend = _query(conn, "SELECT status, COUNT(*) FROM pending_orders GROUP BY status")
    if pend:
        tables.append(
            Table(
                ["주문 상태", "건수"], [[s, str(c)] for s, c in pend], "주문 체결 현황"
            )
        )
    acts = [f"슬리피지 과다 ({_pct(avg)}) — 주문 방식 검토"] if abs(avg) > 0.5 else []
    return QResult(
        "Q10", "Execution Quality", "주문 집행 품질", "Risk", findings, tables, acts
    )


def q11_time_pattern(
    conn: Any, dt: str, strat: str | None = None
) -> QResult:
    tds = _trades(conn, dt, strat)
    if not tds:
        return QResult(
            "Q11",
            "Time Pattern",
            "시간대별 패턴",
            "Health",
            [Finding("info", "매매 없음")],
        )
    _SLOTS = ["09:11-10:00", "10:00-11:30", "11:30-13:00", "13:00-14:30", "14:30-15:10"]
    _BOUNDS = [1000, 1130, 1300, 1430, 1510]
    slots: dict[str, list[float]] = {s: [] for s in _SLOTS}
    for t in tds:
        ea = str(t.get("entered_at", ""))
        pnl = _sf(t.get("pnl_pct"))
        try:
            hm = int(ea[11:13]) * 100 + int(ea[14:16]) if len(ea) > 16 else 0
        except (ValueError, IndexError):
            continue
        for i, b in enumerate(_BOUNDS):
            if hm < b:
                slots[_SLOTS[i]].append(pnl)
                break
    rows = []
    for s, ps in slots.items():
        rows.append(
            [
                s,
                str(len(ps)),
                _pct(sum(ps) / len(ps)),
                f"{sum(1 for p in ps if p > 0)}/{len(ps)}",
            ]
            if ps
            else [s, "0", "-", "-"]
        )
    return QResult(
        "Q11",
        "Time Pattern",
        "시간대별 패턴",
        "Health",
        tables=[
            Table(
                ["시간대", "매매 수", "평균 수익률", "승률"], rows, "시간대별 매매 성과"
            )
        ],
    )


def q12_health_score(
    conn: Any, dt: str, lookback: int = 20, strat: str | None = None
) -> QResult:
    start = _bdays_back(dt, lookback)
    q = "SELECT strategy,pnl_pct,exit_reason,entry_price,exit_price,signal_price FROM trades WHERE entered_at::date>=%s AND entered_at::date<=%s"
    p: list[Any] = [start, dt]
    if strat:
        q += " AND strategy=%s"
        p.append(strat)
    raw = _query(conn, q, p)
    if not raw:
        return QResult(
            "Q12",
            "Strategy Health Score",
            "전략 건강도",
            "Health",
            findings=[
                Finding("info", f"최근 {lookback}일 매매 기록 없음 — 건강도 산출 불가")
            ],
        )
    st: dict[str, list[dict[str, Any]]] = {}
    for r in raw:
        st.setdefault(r[0], []).append(
            {
                "pnl_pct": _sf(r[1]),
                "entry_price": _sf(r[3]),
                "exit_price": _sf(r[4]),
                "signal_price": _sf(r[5]),
            }
        )
    rows: list[list[str]] = []
    for s, tds in sorted(st.items()):
        pnls = [t["pnl_pct"] for t in tds]
        n = len(pnls)
        wins, losses = [p for p in pnls if p > 0], [p for p in pnls if p <= 0]
        wr = len(wins) / n * 100 if n else 0
        aw = sum(wins) / len(wins) if wins else 0
        al = abs(sum(losses) / len(losses)) if losses else 0.01
        pf = aw / al if al > 0 else 10
        # Profitability (30 pts) = Win Rate tier (15) + Profit Factor tier (15)
        wr_pts = 15 if wr >= 60 else 12 if wr >= 50 else 8 if wr >= 40 else 0
        pf_pts = 15 if pf >= 2.0 else 12 if pf >= 1.5 else 8 if pf >= 1.0 else 0
        prof = wr_pts + pf_pts
        if n > 1:
            mn = sum(pnls) / n
            cons = max(0, 30 - math.sqrt(sum((p - mn) ** 2 for p in pnls) / n) * 5)
        else:
            cons = 15.0
        cum, pk, mdd = [], 0.0, 0.0
        for p in pnls:
            cum.append(cum[-1] + p if cum else p)
        for c in cum:
            pk = max(pk, c)
            mdd = max(mdd, pk - c)
        risk = max(0, 20 - mdd * 2)
        # Execution Efficiency (20 pts) — slippage-based fallback
        sls = [
            abs(t["entry_price"] - t["signal_price"]) / t["signal_price"] * 100
            for t in tds
            if t["signal_price"] > 0
        ]
        eff = max(0, 20 - sum(sls) / len(sls) * 20) if sls else 10.0
        total = prof + cons + risk + eff
        clr = (
            "🟢"
            if total >= 80
            else "🟡"
            if total >= 60
            else "🟠"
            if total >= 40
            else "🔴"
        )
        rows.append(
            [s, _fmt(prof), _fmt(cons), _fmt(risk), _fmt(eff), f"{clr} {_fmt(total)}"]
        )
    return QResult(
        "Q12",
        "Strategy Health Score",
        "전략 건강도",
        "Health",
        tables=[
            Table(
                [
                    "Strategy",
                    "Prof (30)",
                    "Cons (30)",
                    "Risk (20)",
                    "Eff (20)",
                    "Total (100)",
                ],
                rows,
                f"전략 건강도 (최근 {lookback}일)",
            )
        ],
    )


def _bdays_back(ds: str, n: int) -> str:
    return (
        datetime.strptime(ds, "%Y-%m-%d").date() - timedelta(days=int(n * 1.5))
    ).isoformat()


# --- Guardrail validation (strategy-composer rules) ---

# Archetype-specific parameter ranges from compatibility-matrix.md §4
ARCHETYPE_RANGES: dict[str, dict[str, Any]] = {
    "trend_following": {
        "sl_min": 8,
        "sl_max": 15,
        "trailing": "trailing_ma",
        "max_hold": (60, 120),
    },
    "breakout": {
        "sl_min": 5,
        "sl_max": 10,
        "trailing": "crosses_below",
        "max_hold": (30, 90),
    },
    "mean_reversion": {
        "sl_min": 5,
        "sl_max": 8,
        "trailing": "trailing_ma_short",
        "max_hold": (10, 30),
    },
    "mean_reversion_intraday": {
        "sl_min": 2,
        "sl_max": 3,
        "trailing": "trailing_ma",
        "max_hold": (1, 5),
    },
    "intraday_momentum": {
        "sl_min": 1.5,
        "sl_max": 3,
        "trailing": "trailing_stop",
        "max_hold": "eod",
    },
    "intraday_reversion": {
        "sl_min": 2,
        "sl_max": 3,
        "trailing": "trailing_ma",
        "max_hold": (1, 5),
    },
}

# strategy name → archetype family mapping heuristic
_ARCHETYPE_KEYWORDS: list[tuple[str, list[str]]] = [
    ("trend_following", ["leader", "ma_align", "macd", "ichimoku", "adx", "psar"]),
    ("breakout", ["oneil", "donchian", "bb_squeeze", "new_high"]),
    ("mean_reversion", ["vwap_reversal", "bb_rev", "rsi_div", "stoch"]),
    ("mean_reversion_intraday", ["vwap_intra", "dbb_vp"]),
    ("intraday_momentum", ["pullback", "orb"]),
]

_INTRADAY_ARCHETYPES: frozenset[str] = frozenset({
    "intraday_momentum",
    "mean_reversion_intraday",
    "intraday_reversion",
})


def _guess_archetype(name: str, cfg: dict[str, Any]) -> str:
    """Infer archetype family from strategy name."""
    low = name.lower()
    for arch, keywords in _ARCHETYPE_KEYWORDS:
        for kw in keywords:
            if kw in low:
                return arch
    return "trend_following"


def _is_swing(cfg: dict[str, Any], archetype: str) -> bool:
    return archetype not in _INTRADAY_ARCHETYPES


def _is_intraday(cfg: dict[str, Any], archetype: str) -> bool:
    return archetype in _INTRADAY_ARCHETYPES


def validate_suggestion(
    strategy_cfg: dict[str, Any],
    param: str,
    new_value: Any,
    archetype: str,
) -> tuple[bool, str]:
    """Check if a parameter suggestion violates strategy-composer guardrails.

    Returns: (is_valid, reason_if_invalid)
    """
    ranges = ARCHETYPE_RANGES.get(archetype, {})

    # HARD BLOCK: direction must be 'long' on KRX
    if param == "direction" and new_value != "long":
        return (False, "❌ KRX 리테일 숏 불가 (direction: long 필수)")

    # HARD BLOCK: kill_switch must never be in disabled_gates
    if param == "disabled_gates":
        if isinstance(new_value, list) and "kill_switch" in new_value:
            return (False, "❌ kill_switch 비활성화 금지")
        if isinstance(new_value, list) and "position_exists" in new_value:
            return (False, "❌ position_exists 비활성화 금지")

    # HARD BLOCK: swing SL must be >= 5%
    if param == "stop_loss_pct" and _is_swing(strategy_cfg, archetype):
        if isinstance(new_value, (int, float)) and new_value < 5:
            return (False, "❌ 스윙 SL < 5% 금지 (whipsaw trap)")

    # HARD BLOCK: intraday SL must be <= 5%
    if param == "stop_loss_pct" and _is_intraday(strategy_cfg, archetype):
        if isinstance(new_value, (int, float)) and new_value > 5:
            return (False, "❌ 인트라데이 SL > 5% 금지 (과도한 손실)")

    # HARD BLOCK: intraday must have eod_exit or max_hold
    if param == "max_hold" and _is_intraday(strategy_cfg, archetype):
        if new_value is None or new_value == 0:
            return (False, "❌ 인트라데이 max_hold/eod_exit 필수")

    # WARNING: SL mismatch — exit.stop_loss.pct must stay in sync
    if param == "stop_loss_pct":
        suggestions_notes: list[str] = []
        suggestions_notes.append("⚠️ exit.stop_loss.pct도 동일하게 변경 필요")

    # WARNING: swing + trailing_stop (trailing_ma preferred)
    if param == "trailing_stop" and _is_swing(strategy_cfg, archetype):
        return (False, "❌ 스윙 전략에 trailing_stop 비호환 (trailing_ma 권장)")

    # Archetype SL range check
    if param == "stop_loss_pct" and isinstance(new_value, (int, float)):
        sl_min = ranges.get("sl_min")
        sl_max = ranges.get("sl_max")
        if sl_min is not None and new_value < sl_min:
            return (False, f"❌ {archetype} SL 최소 {sl_min}% (제안: {new_value}%)")
        if sl_max is not None and new_value > sl_max:
            return (False, f"❌ {archetype} SL 최대 {sl_max}% (제안: {new_value}%)")

    # Archetype max_hold range check
    if param == "max_hold" and isinstance(new_value, (int, float)):
        mh = ranges.get("max_hold")
        if isinstance(mh, tuple) and len(mh) == 2:
            if new_value < mh[0] or new_value > mh[1]:
                return (False, f"❌ {archetype} max_hold 범위 [{mh[0]}-{mh[1]}] 벗어남")

    return (True, "")


def _load_all_strategies(cfg_path: str | None) -> dict[str, dict[str, Any]]:
    """Load all strategies from strategies.yaml."""
    if not cfg_path or yaml is None:
        return {}
    p = Path(cfg_path)
    if not p.exists():
        return {}
    with open(p) as f:
        cfg = yaml.safe_load(f)
    return cfg.get("strategies", {})


def _health_grade(score: float) -> str:
    if score >= 80:
        return "🟢 Healthy"
    if score >= 60:
        return "🟡 Watch"
    if score >= 40:
        return "🟠 Warn"
    return "🔴 Sick"


def _extract_q2_condition_freqs(q2: QResult) -> dict[str, int]:
    """Extract condition fail frequencies from Q2 tables."""
    freq: dict[str, int] = {}
    for t in q2.tables:
        if "탈락 빈도" in t.caption:
            for row in t.rows:
                if len(row) >= 2:
                    try:
                        freq[row[0]] = int(row[1])
                    except (ValueError, IndexError):
                        pass
    return freq


def _extract_entry_scores(q3: QResult) -> list[float]:
    """Extract Entry Score values from Q3 table."""
    scores: list[float] = []
    for t in q3.tables:
        for row in t.rows:
            if len(row) >= 7:
                try:
                    val = float(row[6].replace("%", ""))
                    scores.append(val)
                except (ValueError, IndexError):
                    pass
    return scores


def _extract_entry_improvements(q4: QResult) -> list[float]:
    """Extract improvement percentages from Q4 table."""
    imps: list[float] = []
    for t in q4.tables:
        for row in t.rows:
            if len(row) >= 6:
                try:
                    val = float(row[5].replace("%", ""))
                    imps.append(val)
                except (ValueError, IndexError):
                    pass
    return imps


def _extract_exit_stats(q5: QResult) -> dict[str, tuple[int, float]]:
    """Extract exit reason → (count, avg_pnl) from Q5 table."""
    stats: dict[str, tuple[int, float]] = {}
    for t in q5.tables:
        for row in t.rows:
            if len(row) >= 3:
                try:
                    reason = row[0]
                    count = int(row[1])
                    avg = float(row[2].replace("%", ""))
                    stats[reason] = (count, avg)
                except (ValueError, IndexError):
                    pass
    return stats


def _extract_exit_efficiencies(q6: QResult) -> list[float]:
    """Extract Exit Efficiency values from Q6 table."""
    effs: list[float] = []
    for t in q6.tables:
        for row in t.rows:
            if len(row) >= 7:
                try:
                    val = float(row[6].replace("%", ""))
                    effs.append(val)
                except (ValueError, IndexError):
                    pass
    return effs


def _extract_false_rejection_rate(q7: QResult) -> float:
    """Extract False Rejection Rate from Q7 findings."""
    for f in q7.findings:
        if "False Rejection Rate" in f.message:
            try:
                return float(f.message.split(":")[1].strip().replace("%", ""))
            except (ValueError, IndexError):
                pass
    return 0.0


def _extract_health_scores(q12: QResult) -> dict[str, float]:
    """Extract strategy → health score from Q12 table."""
    scores: dict[str, float] = {}
    for t in q12.tables:
        for row in t.rows:
            if len(row) >= 6:
                try:
                    name = row[0]
                    raw = row[5].split()[-1]  # "🟢 75.00" → "75.00"
                    scores[name] = float(raw)
                except (ValueError, IndexError):
                    pass
    return scores


@dataclass
class Suggestion:
    """A single parameter adjustment suggestion."""

    param: str
    current: str
    proposed: str
    rationale: str
    valid: bool
    validation_msg: str


def _suggest_from_q2(q_map: dict[str, QResult]) -> list[Suggestion]:
    """Q2: Missed Opportunity → Screener relaxation suggestions."""
    q2 = q_map.get("Q2")
    if not q2:
        return []
    freq = _extract_q2_condition_freqs(q2)
    total_missed = sum(freq.values()) if freq else 0
    out: list[Suggestion] = []
    for cond_label, count in freq.items():
        if total_missed > 0 and count / max(total_missed, 1) > 0.3:
            out.append(
                Suggestion(
                    param=f"screener: {cond_label}",
                    current="현재 기준",
                    proposed="임계값 완화",
                    rationale=f"Q2: 놓친 종목 {count}건이 이 조건에서 탈락 ({count}/{total_missed})",
                    valid=True,
                    validation_msg="✅ 스크리너 조건 (가드레일 범위 외)",
                )
            )
    return out


def _suggest_from_q3_q4(
    q_map: dict[str, QResult],
    risk: dict[str, Any],
) -> list[Suggestion]:
    """Q3/Q4: Entry Timing → Entry parameter suggestions."""
    out: list[Suggestion] = []
    q3 = q_map.get("Q3")
    if q3:
        scores = _extract_entry_scores(q3)
        avg_score = sum(scores) / len(scores) if scores else 50
        if avg_score < 40:
            out.append(
                Suggestion(
                    param="entry: order_type",
                    current="현재 설정",
                    proposed="limit (지연 진입 검토)",
                    rationale=f"Q3: 평균 Entry Score {_pct(avg_score)} — 진입 타이밍 불량",
                    valid=True,
                    validation_msg="✅ 주문 방식 변경",
                )
            )
    q4 = q_map.get("Q4")
    if q4:
        imps = _extract_entry_improvements(q4)
        avg_imp = sum(imps) / len(imps) if imps else 0
        if avg_imp > 2 and risk.get("cooldown_bars") is None:
            out.append(
                Suggestion(
                    param="risk: cooldown_bars",
                    current="미설정",
                    proposed="3",
                    rationale=f"Q4: 평균 진입 개선 여지 {_pct(avg_imp)} — cooldown 추가 권장",
                    valid=True,
                    validation_msg="✅ 범위 내",
                )
            )
    return out


def _suggest_from_q5(
    q_map: dict[str, QResult],
    cfg: dict[str, Any],
    archetype: str,
) -> list[Suggestion]:
    """Q5: Exit Quality → Stop-loss adjustment suggestions."""
    q5 = q_map.get("Q5")
    if not q5:
        return []
    risk = cfg.get("risk", {})
    exit_stats = _extract_exit_stats(q5)
    sl_stats = exit_stats.get("sl_exit") or exit_stats.get("stop_loss")
    if not sl_stats or sl_stats[0] < 2 or sl_stats[1] >= -2:
        return []
    current_sl = risk.get("stop_loss_pct", 0)
    proposed_sl = min(current_sl + 2, 15)
    ok, msg = validate_suggestion(cfg, "stop_loss_pct", proposed_sl, archetype)
    return [
        Suggestion(
            param="risk: stop_loss_pct",
            current=_pct(current_sl),
            proposed=_pct(proposed_sl),
            rationale=f"Q5: SL 청산 {sl_stats[0]}건, 평균 {_pct(sl_stats[1])}",
            valid=ok,
            validation_msg=f"✅ {archetype} 범위 내" if ok else msg,
        )
    ]


def _suggest_from_q6(
    q_map: dict[str, QResult],
    cfg: dict[str, Any],
    archetype: str,
) -> list[Suggestion]:
    """Q6: Better Exit → Trailing parameter suggestions."""
    q6 = q_map.get("Q6")
    if not q6:
        return []
    effs = _extract_exit_efficiencies(q6)
    avg_eff = sum(effs) / len(effs) if effs else 50
    if avg_eff >= 50:
        return []
    if _is_swing(cfg, archetype):
        return [
            Suggestion(
                param="exit: trailing_ma",
                current="현재 설정",
                proposed="trailing_ma 파라미터 조정 (더 타이트하게)",
                rationale=f"Q6: Exit Efficiency {_pct(avg_eff)} — 청산 효율 낮음",
                valid=True,
                validation_msg="✅ 범위 내",
            )
        ]
    if _is_intraday(cfg, archetype):
        ok, msg = validate_suggestion(cfg, "trailing_stop", 1.5, archetype)
        if ok:
            return [
                Suggestion(
                    param="exit: trailing_stop",
                    current="현재 설정",
                    proposed="trailing_stop 1.5%",
                    rationale=f"Q6: Exit Efficiency {_pct(avg_eff)} — trailing 검토",
                    valid=ok,
                    validation_msg="✅ 범위 내",
                )
            ]
    return []


def _suggest_from_q7(q_map: dict[str, QResult]) -> list[Suggestion]:
    """Q7: Risk Gates → Gate adjustment suggestions."""
    q7 = q_map.get("Q7")
    if not q7:
        return []
    fr = _extract_false_rejection_rate(q7)
    if fr <= 30:
        return []
    return [
        Suggestion(
            param="risk: gate thresholds",
            current=f"False Rejection {_pct(fr)}",
            proposed="가장 공격적인 게이트 임계값 완화",
            rationale=f"Q7: False Rejection Rate {_pct(fr)} — 과잉 거절",
            valid=True,
            validation_msg="✅ 게이트 조정 (가드레일 범위 외)",
        )
    ]


def _suggest_from_q12(
    name: str,
    q_map: dict[str, QResult],
    risk: dict[str, Any],
) -> list[Suggestion]:
    """Q12: Health Score → Enable/disable suggestions."""
    q12 = q_map.get("Q12")
    if not q12:
        return []
    health_scores = _extract_health_scores(q12)
    hs = health_scores.get(name, -1)
    if 0 <= hs < 40:
        return [
            Suggestion(
                param="enabled",
                current="true",
                proposed="false",
                rationale=f"Q12: Health Score {_fmt(hs)} (🔴 Sick) — 전략 비활성화 권장",
                valid=True,
                validation_msg="✅ 비활성화 권장",
            )
        ]
    if 40 <= hs < 60:
        return [
            Suggestion(
                param="risk: risk_pct_per_trade",
                current=str(risk.get("risk_pct_per_trade", "?")),
                proposed="50% 감소",
                rationale=f"Q12: Health Score {_fmt(hs)} (🟠 Warn) — 포지션 축소 권장",
                valid=True,
                validation_msg="⚠️ 2주 모니터링 후 판단",
            )
        ]
    return []


def _generate_suggestions_for_strategy(
    name: str,
    cfg: dict[str, Any],
    archetype: str,
    q_results: list[QResult],
) -> list[Suggestion]:
    """Generate parameter suggestions for a single strategy based on Q1-Q12."""
    risk = cfg.get("risk", {})
    q_map = {r.question_id: r for r in q_results}
    suggestions: list[Suggestion] = []
    suggestions.extend(_suggest_from_q2(q_map))
    suggestions.extend(_suggest_from_q3_q4(q_map, risk))
    suggestions.extend(_suggest_from_q5(q_map, cfg, archetype))
    suggestions.extend(_suggest_from_q6(q_map, cfg, archetype))
    suggestions.extend(_suggest_from_q7(q_map))
    suggestions.extend(_suggest_from_q12(name, q_map, risk))
    return suggestions


def q13_adjustment_recommendations(
    conn: Any,
    config_path: str | None,
    date_str: str,
    lookback: int,
    q_results: list[QResult],
) -> QResult:
    """Generate per-strategy parameter adjustment recommendations.

    Cross-references Q1-Q12 findings → specific YAML parameter changes.
    Validates each suggestion against strategy-composer guardrails.
    """
    strategies = _load_all_strategies(config_path)
    if not strategies:
        return QResult(
            "Q13",
            "Adjustment Recommendations",
            "전략 파라미터 조정 제안",
            "Adjustment",
            findings=[Finding("info", "strategies.yaml 로드 불가 — 조정 제안 생략")],
        )

    q12 = next((r for r in q_results if r.question_id == "Q12"), None)
    health_scores = _extract_health_scores(q12) if q12 else {}

    all_findings: list[Finding] = []
    all_tables: list[Table] = []
    all_actions: list[str] = []
    immediate: list[str] = []
    backtest: list[str] = []
    deferred: list[str] = []

    enabled_strategies = {
        name: cfg for name, cfg in strategies.items() if cfg.get("enabled", False)
    }

    if not enabled_strategies:
        return QResult(
            "Q13",
            "Adjustment Recommendations",
            "전략 파라미터 조정 제안",
            "Adjustment",
            findings=[Finding("info", "활성 전략 없음 — 조정 제안 생략")],
        )

    for name, cfg in sorted(enabled_strategies.items()):
        archetype = _guess_archetype(name, cfg)
        hs = health_scores.get(name, -1)
        grade = _health_grade(hs) if hs >= 0 else "—"

        suggestions = _generate_suggestions_for_strategy(
            name,
            cfg,
            archetype,
            q_results,
        )

        if not suggestions:
            continue

        rows: list[list[str]] = []
        for s in suggestions:
            prefix = "❌ " if not s.valid else ""
            rows.append(
                [
                    f"{prefix}{s.param}",
                    s.current,
                    s.proposed if s.valid else "(제안 불가)",
                    s.rationale,
                    s.validation_msg,
                ]
            )

            # Categorize for summary
            if not s.valid:
                deferred.append(f"{name}: {s.param} — {s.validation_msg}")
            elif "Sick" in s.rationale or "즉시" in s.rationale:
                immediate.append(f"{name}: {s.param} → {s.proposed}")
            else:
                backtest.append(f"{name}: {s.param} → {s.proposed}")

        arch_label = archetype.replace("_", " ").title()
        caption = f"{name} ({arch_label} · {grade})"
        all_tables.append(
            Table(
                ["파라미터", "현재값", "제안값", "근거", "검증"],
                rows,
                caption,
            )
        )

    all_findings.append(
        Finding(
            "info",
            f"strategy-composer 가드레일 검증 완료. "
            f"제안 {sum(len(t.rows) for t in all_tables)}건 "
            f"(유효 {sum(len(t.rows) for t in all_tables) - len(deferred)}건, "
            f"HARD BLOCK {len(deferred)}건)",
        )
    )

    # Summary action items
    if immediate:
        all_actions.append("즉시 변경 권장: " + "; ".join(immediate))
    if backtest:
        all_actions.append("백테스트 후 변경: " + "; ".join(backtest))
    if deferred:
        all_actions.append("변경 보류 (가드레일): " + "; ".join(deferred))

    return QResult(
        "Q13",
        "Adjustment Recommendations",
        "전략 파라미터 조정 제안",
        "Adjustment",
        all_findings,
        all_tables,
        all_actions,
    )


# --- Report generation ---


def _render_table(t: Table) -> str:
    if not t.rows:
        return ""
    lines = []
    if t.caption:
        lines.append(f"**{t.caption}**\n")
    lines.append("| " + " | ".join(t.headers) + " |")
    lines.append("| " + " | ".join("---" for _ in t.headers) + " |")
    for r in t.rows:
        lines.append("| " + " | ".join(str(c) for c in r) + " |")
    lines.append("")
    return "\n".join(lines)


def _render_q(r: QResult) -> str:
    lines = [f"### {r.question_id}. {r.title_kr}", ""]
    for f in r.findings:
        px = {"info": "ℹ️", "warning": "⚠️", "critical": "🚨"}.get(f.level, "")
        lines.append(f"{px} {f.message}")
    if r.findings:
        lines.append("")
    for t in r.tables:
        lines.append(_render_table(t))
    if r.action_items:
        lines.append("**Action Items:**")
        for a in r.action_items:
            lines.append(f"- {a}")
        lines.append("")
    return "\n".join(lines)


def generate_report(
    results: list[QResult], dt: str, dsn: str, sf: str | None, lb: int
) -> str:
    now = datetime.now().strftime("%Y-%m-%d %H:%M KST")
    lines = [
        f"# 📊 Post-Market Review — {dt}",
        "",
        f"> Generated: {now}",
        f"> DB: {dsn} | Strategies: {sf or 'all'} | Lookback: {lb} days",
        "",
    ]
    q8 = next((r for r in results if r.question_id == "Q8"), None)
    if q8:
        lines += [
            "## 시장 환경 (Q8)",
            "",
            _render_q(q8).replace(f"### Q8. {q8.title_kr}\n\n", ""),
            "---",
            "",
        ]
    for dim, heading in [
        ("Screening", "Screening (Q1-Q2)"),
        ("Execution", "Execution (Q3-Q6)"),
        ("Risk", "Risk (Q7-Q10)"),
        ("Health", "Health (Q11-Q12)"),
    ]:
        dr = [r for r in results if r.dimension == dim and r.question_id != "Q8"]
        if not dr:
            continue
        lines += [f"## {heading}", ""]
        for r in dr:
            lines.append(_render_q(r))
        lines += ["---", ""]
    # Q13: Adjustment Recommendations (after all dimensions, before summary)
    q13 = next((r for r in results if r.question_id == "Q13"), None)
    if q13 and (q13.tables or q13.findings):
        lines += [
            "## 📐 전략 파라미터 조정 제안",
            "",
            "> strategy-composer 가드레일 검증 완료. ❌ = HARD BLOCK 위반으로 제안 불가.",
            "",
        ]
        for f in q13.findings:
            px = {"info": "ℹ️", "warning": "⚠️", "critical": "🚨"}.get(f.level, "")
            lines.append(f"{px} {f.message}")
        lines.append("")
        for t in q13.tables:
            lines.append(f"### {t.caption}")
            lines.append("")
            lines.append(_render_table(t))
        if q13.action_items:
            lines.append("### ⚠️ 변경 전 확인사항")
            lines.append("")
            lines.append("1. strategy-composer 스킬의 호환성 매트릭스 확인")
            lines.append("2. 백테스트 후 적용 권장")
            lines.append("3. 한 번에 1-2개 파라미터만 변경 (A/B 테스트)")
            lines.append("")
        lines += ["---", ""]
    lines += ["## 📋 Summary & Action Items", ""]
    crit, warn, sugg = [], [], []
    for r in results:
        for a in r.action_items:
            bucket = (
                crit
                if any(f.level == "critical" for f in r.findings)
                else warn
                if any(f.level == "warning" for f in r.findings)
                else sugg
            )
            bucket.append(f"[{r.question_id}] {a}")
    if crit:
        lines += ["### 🚨 즉시 조치 필요"] + [f"- {c}" for c in crit] + [""]
    if warn:
        lines += ["### ⚠️ 모니터링 권장"] + [f"- {w}" for w in warn] + [""]
    if sugg:
        lines += ["### 💡 파라미터 조정 제안"] + [f"- {s}" for s in sugg] + [""]
    if not crit and not warn and not sugg:
        lines.append("특이사항 없음.\n")
    # Q13 adjustment summary
    if q13 and q13.action_items:
        lines += ["### 파라미터 조정 제안 요약", ""]
        for a in q13.action_items:
            prefix = (
                "- **"
                if a.startswith("즉시")
                else "- **"
                if a.startswith("백테스트")
                else "- **"
            )
            label = a.split(":")[0]
            rest = ":".join(a.split(":")[1:]) if ":" in a else ""
            lines.append(f"- **{label}**:{rest}")
        lines.append("")
    return "\n".join(lines)


# --- Orchestrator ---


def _get_connection(
    host: str | None = None,
    port: int | None = None,
    dbname: str | None = None,
    user: str | None = None,
    password: str | None = None,
) -> Any:
    """Create a PostgreSQL connection using provided params or env vars."""
    if psycopg2 is None:
        raise ImportError("psycopg2 is required. Install with: pip install psycopg2-binary")
    return psycopg2.connect(
        host=host or os.environ.get("POSTGRES_HOST", "127.0.0.1"),
        port=port or int(os.environ.get("POSTGRES_PORT", "5432")),
        dbname=dbname or os.environ.get("POSTGRES_DB", "trading"),
        user=user or os.environ.get("POSTGRES_USER", "postgres"),
        password=password or os.environ.get("POSTGRES_PASSWORD", "postgres"),
    )


def run_review(
    config_path: str | None = None,
    analysis_date: str | None = None,
    strategy: str | None = None,
    top_n: int = 20,
    output_dir: str = "docs/analysis",
    lookback: int = 20,
    pg_host: str | None = None,
    pg_port: int | None = None,
    pg_dbname: str | None = None,
    pg_user: str | None = None,
    pg_password: str | None = None,
) -> str:
    """Run full 12Q + Adjustment post-market review. Returns the output file path."""
    dt = analysis_date or date.today().isoformat()
    conn = _get_connection(pg_host, pg_port, pg_dbname, pg_user, pg_password)
    dsn_label = f"postgresql://{pg_host or '127.0.0.1'}:{pg_port or 5432}/{pg_dbname or 'trading'}"
    try:
        row = _query_one(conn, "SELECT COUNT(*) FROM daily_bars WHERE date=%s", (dt,))
        if row and row[0] == 0:
            rpt = f"# 📊 Post-Market Review — {dt}\n\n> 휴장일 — 일봉 데이터 없음\n"
            out = _write_report(rpt, dt, output_dir)
            return out
        results = [
            q1_screener_quality(conn, dt, strategy),
            q2_missed_opportunities(conn, config_path, dt, strategy, top_n),
            q3_entry_timing(conn, dt, strategy),
            q4_better_entry(conn, dt, strategy),
            q5_exit_quality(conn, dt, strategy),
            q6_better_exit(conn, dt, strategy),
            q7_risk_gates(conn, dt, strategy),
            q8_market_regime(conn, dt, strategy),
            q9_portfolio_concentration(conn, dt, config_path, strategy),
            q10_execution_quality(conn, dt, strategy),
            q11_time_pattern(conn, dt, strategy),
            q12_health_score(conn, dt, lookback, strategy),
        ]
        # Q13: Cross-reference all Q1-Q12 findings → parameter adjustment suggestions
        q13 = q13_adjustment_recommendations(conn, config_path, dt, lookback, results)
        results.append(q13)
        rpt = generate_report(results, dt, dsn_label, strategy, lookback)
        out = _write_report(rpt, dt, output_dir)
        return out
    finally:
        conn.close()


def _write_report(content: str, dt: str, output_dir: str) -> str:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    fp = out / f"{dt.replace('-', '')}-auto-trading-analytics.md"
    fp.write_text(content, encoding="utf-8")
    return str(fp)


# --- CLI ---


def main() -> None:
    ap = argparse.ArgumentParser(
        description="12Q + Adjustment Post-Market Analysis for auto-trading"
    )
    ap.add_argument("--host", default=None, help="PostgreSQL host (default: POSTGRES_HOST env or 127.0.0.1)")
    ap.add_argument("--port", type=int, default=None, help="PostgreSQL port (default: POSTGRES_PORT env or 5432)")
    ap.add_argument("--dbname", default=None, help="PostgreSQL database (default: POSTGRES_DB env or trading)")
    ap.add_argument("--user", default=None, help="PostgreSQL user (default: POSTGRES_USER env or postgres)")
    ap.add_argument("--password", default=None, help="PostgreSQL password (default: POSTGRES_PASSWORD env or postgres)")
    ap.add_argument(
        "--config", default="config/strategies.yaml", help="strategies.yaml path"
    )
    ap.add_argument(
        "--date", default=None, help="Analysis date YYYY-MM-DD (default: today)"
    )
    ap.add_argument("--strategy", default=None, help="Specific strategy only")
    ap.add_argument("--top-n", type=int, default=20, help="Missed opportunity top N")
    ap.add_argument("--output", default="docs/analysis/", help="Output directory")
    ap.add_argument(
        "--lookback", type=int, default=20, help="Health score lookback days"
    )
    args = ap.parse_args()
    cfg = args.config if os.path.exists(args.config) else None
    if args.config and not cfg:
        print(f"Warning: config not found: {args.config}", file=sys.stderr)
    out = run_review(
        cfg,
        args.date,
        args.strategy,
        args.top_n,
        args.output,
        args.lookback,
        pg_host=args.host,
        pg_port=args.port,
        pg_dbname=args.dbname,
        pg_user=args.user,
        pg_password=args.password,
    )
    print(f"Report generated: {out}")


if __name__ == "__main__":
    main()
