#!/usr/bin/env python3
"""Validate strategies.yaml for schema, indicator, archetype, and portfolio correctness.

Standalone (stdlib + PyYAML). Exit: 0=pass, 1=warnings, 2=errors.

Usage:
    python validate_strategy.py config/strategies.yaml [--strict]
    from validate_strategy import validate
    result = validate("config/strategies.yaml"); print(result.summary())
"""

from __future__ import annotations
import argparse, re, sys
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any
import yaml

# fmt: off
KNOWN_INDICATORS = frozenset(
    "close open high low volume "
    "SMA_5 SMA_10 SMA_20 SMA_50 SMA_100 SMA_200 EMA_5 EMA_10 EMA_20 EMA_50 "
    "VOL_SMA_20 VOL_SMA_50 VOL_RATIO_20 VOL_RATIO_50 RSI_14 ATR_14 ATR_14_PCT "
    "BB_UPPER_20_2 BB_LOWER_20_2 BB_UPPER_OPEN_20_2 BB_LOWER_OPEN_20_2 "
    "HIGHEST_HIGH_20 HIGHEST_HIGH_50 HIGHEST_HIGH_50_PREV LOWEST_LOW_20 LOWEST_LOW_50 "
    "VWAP VWAP_UPPER_2 VWAP_LOWER_2 VWAP_UPPER_3 VWAP_LOWER_3 VWAP_SLOPE "
    "CHANGE_5D CHANGE_20D "
    "bar_count change_rate current_price vol_increase_rate traded_value abs_change_rate"
    .split())
INDICATOR_PATTERNS = tuple(re.compile(p) for p in [
    r"^SMA_\d+$", r"^EMA_\d+$", r"^VOL_SMA_\d+$", r"^VOL_RATIO_\d+$",
    r"^RSI_\d+$", r"^ATR_\d+$", r"^ATR_\d+_PCT$",
    r"^BB_(UPPER|LOWER)(_OPEN)?_\d+_\d+$",
    r"^HIGHEST_HIGH_\d+(_PREV)?$", r"^LOWEST_LOW_\d+$",
    r"^VWAP_(UPPER|LOWER)_\d+$", r"^CHANGE_\d+D$",
    r"^MACD_(LINE|SIGNAL|HIST).*$", r"^STOCH_[KD]_\d+.*$",
    r"^ADX_\d+$", r"^DI_(PLUS|MINUS)_\d+$", r"^PSAR$",
    r"^ICHI_(TENKAN|KIJUN|SENKOU_A|SENKOU_B|CHIKOU).*$",
    r"^DONCHIAN_(HIGH|LOW)_\d+$", r"^HA_(OPEN|CLOSE|HIGH|LOW)$"])
KNOWN_OPS = frozenset("gt gte lt lte eq in_range not_in_range "
    "gte_pct_of gte_mult crosses_below crosses_above consecutive_below".split())
KNOWN_TYPES = frozenset("stop_loss take_profit take_profit_band trailing_ma trailing_stop "
    "eod_exit max_hold opposite_signal trendmeter orb pullback_breakout scoring "
    "rsi_triple_peak disparity_divergence vwap_zone candle_pattern market_structure".split())
FUTURE_INDICATOR_PATTERNS = tuple(re.compile(p) for p in [
    r"^MACD_(LINE|SIGNAL|HIST)", r"^STOCH_[KD]_\d+", r"^ADX_\d+",
    r"^DI_(PLUS|MINUS)_\d+", r"^PSAR$", r"^ICHI_",
    r"^DONCHIAN_(HIGH|LOW)_\d+", r"^HA_(OPEN|CLOSE|HIGH|LOW)$", r"^FIB_"])
VALID_TF = frozenset({"D", "W", "M", "5", "3", "1", "15", "30", "60"})
_INTRADAY_TIMEFRAMES = frozenset({"1", "3", "5", "15", "30", "60"})
VALID_DS = frozenset({"pykrx", "kis_websocket", "kis_ranking", "kis_rest"})
_REQ = frozenset({"name", "timeframe", "data_source", "enabled"})
_ARCH_LABELS = {
    "trend_following": "Trend Following (MA Alignment)",
    "breakout": "Breakout (New High)",
    "mean_reversion_vwap": "Mean Reversion (VWAP Band)",
    "mean_reversion_bb": "Mean Reversion (Bollinger Band)",
    "intraday_pullback": "Intraday Pullback Breakout",
    "vwap_intraday": "VWAP Intraday Mean Reversion",
    "scoring_custom": "Custom Scoring", "unknown": "Unknown",
}
# fmt: on


def _safe_float(val: object, default: float = 0.0) -> float:
    """Safely convert to float, returning *default* on failure."""
    try:
        return float(val)  # type: ignore[arg-type]
    except (ValueError, TypeError):
        return default


def _safe_int(val: object, default: int = 0) -> int:
    """Safely convert to int, returning *default* on failure."""
    try:
        return int(val)  # type: ignore[arg-type]
    except (ValueError, TypeError):
        return default


class Severity(Enum):
    ERROR = "ERROR"
    WARNING = "WARNING"


E, W = Severity.ERROR, Severity.WARNING


@dataclass(frozen=True)
class Finding:
    severity: Severity
    message: str


@dataclass
class StrategyReport:
    key: str
    name: str
    unit: str  # 'intraday' or 'swing' -- derived from timeframe
    timeframe: str
    enabled: bool
    archetype: str
    findings: list[Finding] = field(default_factory=list)

    @property
    def errors(self) -> list[Finding]:
        return [f for f in self.findings if f.severity is E]

    @property
    def warnings(self) -> list[Finding]:
        return [f for f in self.findings if f.severity is W]


@dataclass
class ValidationResult:
    portfolio_findings: list[Finding] = field(default_factory=list)
    strategy_reports: list[StrategyReport] = field(default_factory=list)
    portfolio_summary: str = ""

    @property
    def total_errors(self) -> int:
        return sum(1 for f in self.portfolio_findings if f.severity is E) + sum(
            len(r.errors) for r in self.strategy_reports
        )

    @property
    def total_warnings(self) -> int:
        return sum(1 for f in self.portfolio_findings if f.severity is W) + sum(
            len(r.warnings) for r in self.strategy_reports
        )

    def summary(self) -> str:
        lines: list[str] = ["=== Strategy Validation Report ===", ""]
        lines.extend(_render_portfolio(self))
        for r in self.strategy_reports:
            lines.extend(_render_strategy(r))
        t = len(self.strategy_reports)
        en = sum(1 for r in self.strategy_reports if r.enabled)
        lines += [
            "=== Summary ===",
            f"Strategies: {t} ({en} enabled, {t - en} disabled)",
            f"Errors: {self.total_errors}",
            f"Warnings: {self.total_warnings}",
        ]
        return "\n".join(lines)


# -- Helpers ------------------------------------------------------------------


def _known(name: str) -> bool:
    return name in KNOWN_INDICATORS or any(p.match(name) for p in INDICATOR_PATTERNS)


def _all_conds(d: dict[str, Any]) -> list[dict[str, Any]]:
    c: list[dict[str, Any]] = list(d.get("screener", {}).get("conditions", []))
    ent = d.get("signal", {}).get("entry", {})
    c += (
        ent.get("conditions", [])
        + ent.get("buy_conditions", [])
        + ent.get("sell_conditions", [])
    )
    c += d.get("signal", {}).get("exit", {}).get("any_of", [])
    return c


def _exit_types(d: dict[str, Any]) -> set[str]:
    return {
        str(c["type"])
        for c in d.get("signal", {}).get("exit", {}).get("any_of", [])
        if c.get("type")
    }


def _is_intraday_strategy(d: dict[str, Any]) -> bool:
    """Infer if strategy is intraday from `timeframe` field.

    Returns True if `timeframe` is in the intraday set (sub-daily numeric minutes).
    Returns False for daily/weekly/monthly timeframes (D, W, M) and unknowns.
    """
    return str(d.get("timeframe", "")).strip() in _INTRADAY_TIMEFRAMES


# -- Layer 1: Schema ---------------------------------------------------------


def _check_schema(d: dict[str, Any]) -> list[Finding]:
    ff: list[Finding] = []
    for f in _REQ:
        if f not in d:
            ff.append(Finding(E, f"missing required field: {f}"))
    tf = str(d.get("timeframe", ""))
    if tf and tf not in VALID_TF:
        ff.append(Finding(E, f"timeframe '{tf}' not in {sorted(VALID_TF)}"))
    ds = d.get("data_source")
    if ds and ds not in VALID_DS:
        ff.append(Finding(E, f"data_source '{ds}' not in {sorted(VALID_DS)}"))
    scr = d.get("screener", {})
    if scr:
        if "schedule" not in scr:
            ff.append(Finding(E, "screener missing 'schedule'"))
        if "conditions" not in scr:
            ff.append(Finding(E, "screener missing 'conditions'"))
    sig = d.get("signal", {})
    if not sig:
        ff.append(Finding(E, "missing 'signal' block"))
    else:
        if "entry" not in sig:
            ff.append(Finding(E, "signal missing 'entry'"))
        ex = sig.get("exit", {})
        if not ex:
            ff.append(Finding(E, "signal missing 'exit'"))
        elif "any_of" not in ex:
            ff.append(Finding(E, "exit missing 'any_of' list"))
    risk = d.get("risk", {})
    if not risk:
        ff.append(Finding(E, "missing 'risk' block"))
    else:
        if "stop_loss_pct" not in risk:
            ff.append(Finding(E, "risk missing 'stop_loss_pct'"))
        if "direction" not in risk:
            ff.append(Finding(E, "risk missing 'direction'"))
    return ff


# -- Layer 2: Indicators & operators ------------------------------------------


def _check_indicators(d: dict[str, Any]) -> list[Finding]:
    ff: list[Finding] = []
    for c in _all_conds(d):
        ind = c.get("indicator")
        if ind and isinstance(ind, str) and not _known(ind):
            ff.append(Finding(W, f"unknown indicator '{ind}' (may be custom/future)"))
        val = c.get("value")
        if isinstance(val, str) and val.isupper() and not _known(val):
            ff.append(Finding(W, f"unknown indicator reference '{val}' in value"))
        op = c.get("op")
        if op and op not in KNOWN_OPS:
            ff.append(Finding(E, f"unknown operator '{op}'"))
        ct = c.get("type")
        if ct and ct not in KNOWN_TYPES:
            ff.append(Finding(W, f"unknown condition type '{ct}'"))
    return ff


# -- Layer 3: Archetype detection & coherence ---------------------------------


def _detect_archetype(d: dict[str, Any]) -> str:
    ent = d.get("signal", {}).get("entry", {})
    is_intraday = _is_intraday_strategy(d)
    if ent.get("type") == "scoring":
        buy = ent.get("buy_conditions", [])
        inds = {c.get("indicator", "") for c in buy}
        tps = {c.get("type", "") for c in buy}
        if any("VWAP" in i for i in inds):
            return "vwap_intraday" if is_intraday else "mean_reversion_vwap"
        if any("BB_LOWER" in i for i in inds):
            return "mean_reversion_bb"
        if "candle_pattern" in tps:
            return "mean_reversion_vwap"
        return "scoring_custom"
    conds = ent.get("conditions", [])
    tps = {c.get("type", "") for c in conds}
    if "pullback_breakout" in tps:
        return "intraday_pullback"
    vals = {str(c.get("value", "")) for c in conds}
    if any("HIGHEST_HIGH" in v and "PREV" in v for v in vals):
        return "breakout"
    if any("VWAP_LOWER" in str(c.get("value", "")) for c in conds):
        return "vwap_intraday" if is_intraday else "mean_reversion_vwap"
    if any("BB_LOWER" in str(c.get("value", "")) for c in conds):
        return "mean_reversion_bb"
    if len([v for v in vals if re.match(r"^(SMA|EMA)_\d+$", v)]) >= 2:
        return "trend_following"
    return "unknown"


def _check_archetype(d: dict[str, Any], arch: str) -> list[Finding]:
    ff: list[Finding] = []
    et = _exit_types(d)
    if arch == "trend_following":
        if not (et & {"trailing_ma", "trailing_stop"}):
            ff.append(
                Finding(
                    W, "trend_following should have trailing_ma or trailing_stop exit"
                )
            )
        if "take_profit_band" in et:
            ff.append(
                Finding(
                    W,
                    "trend_following typically avoids take_profit_band (limits upside)",
                )
            )
    if arch in ("mean_reversion_vwap", "mean_reversion_bb"):
        has_tp = bool(et & {"take_profit", "take_profit_band"})
        has_ind = any(
            c.get("indicator") and c.get("op")
            for c in d.get("signal", {}).get("exit", {}).get("any_of", [])
        )
        if not has_tp and not has_ind:
            ff.append(Finding(W, f"{arch} should have take_profit or band-based exit"))
    return ff


# -- Layer 3b: Signal family detection & archetype mixing --------------------


def _is_future_indicator(name: str) -> bool:
    """Return True if the indicator matches a 🔮 Future pattern."""
    return any(p.match(name) for p in FUTURE_INDICATOR_PATTERNS)


def _detect_signal_family(conditions: list[dict[str, Any]]) -> str | None:
    """Detect the dominant signal family from a list of conditions.

    Returns one of: 'breakout', 'mean_reversion', 'trend_filter',
    'conflicting', or None.
    """
    has_ma_alignment = False
    has_oversold = False
    has_breakout = False

    for c in conditions:
        ind = str(c.get("indicator", ""))
        val = str(c.get("value", ""))
        op = str(c.get("op", ""))
        num_val = c.get("value")

        # MA alignment: close > SMA, SMA > SMA patterns
        if re.match(r"^(close|SMA_\d+|EMA_\d+)$", ind) and op in ("gt", "gte"):
            if re.match(r"^(SMA|EMA)_\d+$", val):
                has_ma_alignment = True

        # Oversold signals: RSI < 50 (meaningful threshold), BB_LOWER/VWAP_LOWER touch
        # RSI < 80 is just "exclude overbought" — not an oversold signal
        if "RSI" in ind and op in ("lt", "lte"):
            if isinstance(num_val, (int, float)) and num_val <= 50:
                has_oversold = True
        if "BB_LOWER" in val or "VWAP_LOWER" in val:
            if op in ("lt", "lte", "crosses_below"):
                has_oversold = True

        # Breakout signals: HIGHEST_HIGH, crosses_above
        if "HIGHEST_HIGH" in val:
            has_breakout = True
        if op == "crosses_above" and "HIGHEST" in val:
            has_breakout = True

    if has_oversold and has_breakout:
        return "conflicting"
    if has_breakout:
        return "breakout"
    if has_oversold:
        return "mean_reversion"
    if has_ma_alignment:
        return "trend_filter"
    return None


def _check_archetype_mixing(d: dict[str, Any]) -> list[Finding]:
    """Hard Block #1: screener archetype family must not conflict with entry."""
    ff: list[Finding] = []
    scr_conds = list(d.get("screener", {}).get("conditions", []))
    if not scr_conds:
        return ff

    ent = d.get("signal", {}).get("entry", {})
    ent_conds = list(ent.get("conditions", []) or ent.get("buy_conditions", []))
    if not ent_conds:
        return ff

    scr_family = _detect_signal_family(scr_conds)
    ent_family = _detect_signal_family(ent_conds)

    if scr_family == "conflicting":
        ff.append(Finding(E, "screener has conflicting signals (oversold + breakout)"))
    if ent_family == "conflicting":
        ff.append(Finding(E, "entry has conflicting signals (oversold + breakout)"))

    # Key conflict: mean_reversion screener + breakout entry (or vice versa)
    # OK: trend_filter screener + mean_reversion entry (추세 내 눌림목)
    conflict_pairs = {
        ("mean_reversion", "breakout"),
        ("breakout", "mean_reversion"),
    }
    if (scr_family, ent_family) in conflict_pairs:
        ff.append(
            Finding(
                E,
                f"archetype mixing: screener is '{scr_family}' "
                f"but entry is '{ent_family}'",
            )
        )
    return ff


def _check_future_indicators(d: dict[str, Any]) -> list[Finding]:
    """Hard Block #10: enabled strategy must not reference future indicators."""
    if not d.get("enabled", True):
        return []
    ff: list[Finding] = []
    seen: set[str] = set()
    for c in _all_conds(d):
        for key in ("indicator", "value"):
            name = c.get(key)
            if (
                isinstance(name, str)
                and name not in seen
                and _is_future_indicator(name)
            ):
                seen.add(name)
                ff.append(
                    Finding(
                        E,
                        f"enabled strategy references future indicator '{name}' "
                        "(not yet implemented)",
                    )
                )
    return ff


def _check_conflicting_entry_exit(d: dict[str, Any], arch: str) -> list[Finding]:
    """Hard Block #11: entry archetype must not conflict with exit type."""
    ff: list[Finding] = []
    et = _exit_types(d)
    exit_conds = d.get("signal", {}).get("exit", {}).get("any_of", [])

    # Trend Following entry + Mean Reversion exit (take_profit to band)
    if arch == "trend_following" and "take_profit_band" in et:
        band_targets = [
            str(c.get("indicator", ""))
            for c in exit_conds
            if c.get("type") == "take_profit_band"
        ]
        if any("BB_" in t or "VWAP_" in t for t in band_targets):
            ff.append(
                Finding(
                    E,
                    "trend_following entry + band-based take_profit exit "
                    "(limits trend upside)",
                )
            )

    # Breakout entry + BB upper take_profit (breakout expects continuation)
    if arch == "breakout" and "take_profit_band" in et:
        band_targets = [
            str(c.get("indicator", ""))
            for c in exit_conds
            if c.get("type") == "take_profit_band"
        ]
        if any("BB_UPPER" in t for t in band_targets):
            ff.append(
                Finding(
                    E,
                    "breakout entry + BB upper take_profit "
                    "(caps breakout momentum at band)",
                )
            )

    # Mean Reversion entry + Trailing stop (expects continuation, not reversion)
    if arch.startswith("mean_reversion") and "trailing_stop" in et:
        ff.append(
            Finding(
                W,
                "mean_reversion entry + trailing_stop exit "
                "(trailing expects continuation, not reversion)",
            )
        )

    return ff


def _check_hard_blocks(d: dict[str, Any]) -> list[Finding]:
    ff: list[Finding] = []
    risk = d.get("risk", {})
    is_intraday = _is_intraday_strategy(d)
    dis = risk.get("disabled_gates", [])
    sl = _safe_float(risk.get("stop_loss_pct", 0))
    if risk.get("direction") == "both":
        ff.append(
            Finding(E, "direction 'both' is not allowed on KRX (retail cannot short)")
        )
    if "kill_switch" in dis:
        ff.append(Finding(E, "kill_switch must NEVER be disabled"))
    if "position_exists" in dis:
        ff.append(Finding(E, "position_exists must NEVER be disabled"))
    for c in d.get("signal", {}).get("exit", {}).get("any_of", []):
        if (
            c.get("type") == "stop_loss"
            and abs(sl - _safe_float(c.get("pct", 0))) > 0.01
        ):
            ff.append(
                Finding(E, "risk.stop_loss_pct does not match exit stop_loss pct")
            )
            break
    et = _exit_types(d)
    if is_intraday and not (et & {"eod_exit", "max_hold"}):
        ff.append(Finding(E, "intraday strategy must have eod_exit or max_hold"))
    ent = d.get("signal", {}).get("entry", {})
    if ent.get("type") == "scoring" and ent.get("conditions"):
        ff.append(Finding(E, "scoring entry cannot mix with plain AND conditions"))
    if (not is_intraday) and sl < 5:
        ff.append(Finding(E, f"swing stop_loss {sl}% < 5% is too tight (whipsaw risk)"))
    if is_intraday and sl > 5:
        ff.append(Finding(E, f"intraday stop_loss {sl}% > 5% is too wide"))
    return ff


# -- Layer 5: Warnings --------------------------------------------------------


def _check_warnings(d: dict[str, Any], arch: str) -> list[Finding]:
    ff: list[Finding] = []
    risk = d.get("risk", {})
    is_intraday = _is_intraday_strategy(d)
    et = _exit_types(d)
    ent = d.get("signal", {}).get("entry", {})
    if "max_hold" not in et:
        ff.append(Finding(W, "max_hold not set -- consider adding for safety"))
    if is_intraday and not ent.get("once_per_day", False):
        has = any(
            c.get("once_per_day")
            for c in ent.get("conditions", [])
            if isinstance(c, dict)
        )
        if not has:
            ff.append(Finding(W, "intraday with once_per_day=false may over-trade"))
    sl, tp = (
        _safe_float(risk.get("stop_loss_pct", 0)),
        _safe_float(risk.get("take_profit_pct", 0)),
    )
    if sl > 0 and tp > 0 and tp / sl < 1.0:
        ff.append(Finding(W, f"risk/reward ratio {tp}/{sl} = {tp / sl:.2f} < 1:1"))
    if arch.startswith("mean_reversion") and ent.get("cooldown_bars") is None:
        ff.append(
            Finding(W, "mean_reversion without cooldown_bars may re-enter too quickly")
        )
    if (not is_intraday) and "trailing_stop" in et:
        ff.append(
            Finding(W, "swing using trailing_stop -- consider trailing_ma instead")
        )
    return ff


_OPPOSITE_OPS: dict[str, str] = {
    "gt": "lt",
    "gte": "lte",
    "lt": "gt",
    "lte": "gte",
}


def _check_numeric_conflict(
    ind: str,
    ent_op: str,
    ent_val: Any,
    scr_op: str,
    scr_val: Any,
) -> Finding | None:
    """Return a Finding if screener and entry thresholds conflict on *ind*."""
    expected_opposite = _OPPOSITE_OPS.get(scr_op)
    if not expected_opposite or ent_op != expected_opposite:
        return None
    if not isinstance(ent_val, (int, float)) or not isinstance(scr_val, (int, float)):
        return None
    msg = (
        f"screener filters {ind} {scr_op} {scr_val} "
        f"but entry wants {ind} {ent_op} {ent_val} "
        "(screener excludes what entry seeks)"
    )
    if scr_op in ("gt", "gte") and ent_op in ("lt", "lte") and scr_val > ent_val:
        return Finding(W, msg)
    if scr_op in ("lt", "lte") and ent_op in ("gt", "gte") and scr_val < ent_val:
        return Finding(W, msg)
    return None


def _check_direction_coherence(d: dict[str, Any]) -> list[Finding]:
    """W7: warn when screener filters OUT what entry wants IN.

    Example: screener RSI > 70 (overbought filter) + entry RSI < 30 (oversold).
    The screener would exclude stocks the entry signal is looking for.
    """
    ff: list[Finding] = []
    scr_conds = list(d.get("screener", {}).get("conditions", []))
    ent = d.get("signal", {}).get("entry", {})
    ent_conds = list(ent.get("conditions", []) or ent.get("buy_conditions", []))

    if not scr_conds or not ent_conds:
        return ff

    scr_map: dict[str, list[tuple[str, Any]]] = {}
    for c in scr_conds:
        ind = c.get("indicator")
        op = c.get("op")
        val = c.get("value")
        if ind and op:
            scr_map.setdefault(ind, []).append((op, val))

    for c in ent_conds:
        ind = c.get("indicator")
        op = c.get("op")
        val = c.get("value")
        if not ind or not op or ind not in scr_map:
            continue
        for scr_op, scr_val in scr_map[ind]:
            finding = _check_numeric_conflict(ind, op, val, scr_op, scr_val)
            if finding:
                ff.append(finding)
    return ff


# -- Layer 6: Portfolio -------------------------------------------------------


def _check_portfolio(
    raw: dict[str, Any], strats: dict[str, Any]
) -> tuple[list[Finding], str]:
    """Validate per-strategy capital_pct allocations sum <= 100.

    Each strategy YAML may have an optional `capital_pct: float` field.
    Sum across all enabled strategies must not exceed 100.
    Missing `capital_pct` is allowed (no severity INFO available; emitted as
    WARNING with explicit 'optional' wording so it's clear no allocation is
    enforced for that strategy).
    """
    enabled = {
        k: v for k, v in strats.items() if isinstance(v, dict) and v.get("enabled")
    }
    if not enabled:
        return [], "no enabled strategies"
    total = 0.0
    missing: list[str] = []
    parts: list[str] = []
    for name, s in enabled.items():
        pct = s.get("capital_pct")
        if pct is None:
            missing.append(name)
            continue
        try:
            total += float(pct)
            parts.append(f"{name}: {pct}%")
        except (TypeError, ValueError):
            # Treat malformed as missing -- no allocation enforced
            missing.append(name)
    summary = f"capital_pct sum = {total}% ({', '.join(parts) if parts else 'none defined'})"
    ff: list[Finding] = []
    if total > 100:
        ff.append(Finding(E, f"capital_pct sum {total}% exceeds 100%"))
    for name in missing:
        ff.append(
            Finding(
                W,
                f"strategy '{name}' has no capital_pct (optional, no allocation enforced)",
            )
        )
    return ff, summary


# -- Orchestrator -------------------------------------------------------------


def validate(path: str | Path) -> ValidationResult:
    """Validate a strategies.yaml file. Returns a ValidationResult."""
    with Path(path).open(encoding="utf-8") as fh:
        try:
            raw: dict[str, Any] = yaml.safe_load(fh) or {}
        except yaml.YAMLError as exc:
            return ValidationResult(
                portfolio_findings=[Finding(E, f"YAML parse error: {exc}")],
                portfolio_summary=f"YAML parse error: {exc}",
            )
    result = ValidationResult()
    if not isinstance(raw, dict):
        result.portfolio_findings.append(Finding(E, "YAML root is not a mapping"))
        return result
    strats: dict[str, Any] = raw.get("strategies", {})
    if not strats:
        result.portfolio_findings.append(Finding(E, "no 'strategies' key found"))
        return result
    result.portfolio_findings, result.portfolio_summary = _check_portfolio(raw, strats)
    for key, data in strats.items():
        if not isinstance(data, dict):
            result.strategy_reports.append(
                StrategyReport(
                    key=key,
                    name=key,
                    unit="?",
                    timeframe="?",
                    enabled=False,
                    archetype="unknown",
                    findings=[Finding(E, "not a mapping")],
                )
            )
            continue
        arch = _detect_archetype(data)
        rpt = StrategyReport(
            key=key,
            name=data.get("name", key),
            unit=("intraday" if _is_intraday_strategy(data) else "swing"),
            timeframe=str(data.get("timeframe", "?")),
            enabled=bool(data.get("enabled", True)),
            archetype=arch,
        )
        rpt.findings += _check_schema(data) + _check_indicators(data)
        rpt.findings += _check_archetype(data, arch)
        rpt.findings += _check_archetype_mixing(data)
        rpt.findings += _check_future_indicators(data)
        rpt.findings += _check_conflicting_entry_exit(data, arch)
        rpt.findings += _check_hard_blocks(data)
        rpt.findings += _check_warnings(data, arch)
        rpt.findings += _check_direction_coherence(data)
        result.strategy_reports.append(rpt)
    return result


# -- Rendering ----------------------------------------------------------------


def _render_portfolio(r: ValidationResult) -> list[str]:
    lines: list[str] = []
    if r.portfolio_summary:
        err = any(f.severity is E for f in r.portfolio_findings)
        icon = "\u274c" if err else "\u2705"
        lines += [
            "\U0001f4ca Portfolio",
            f"  {icon} {r.portfolio_summary}",
        ]
    for f in r.portfolio_findings:
        icon = "\u274c" if f.severity is E else "\u26a0\ufe0f"
        lines.append(f"  {icon} {f.severity.value}: {f.message}")
    lines.append("")
    return lines


def _render_strategy(rpt: StrategyReport) -> list[str]:
    st = "enabled" if rpt.enabled else "disabled"
    lines = [
        f"\U0001f4cb Strategy: {rpt.key} ({rpt.unit} / {rpt.timeframe} / {st})",
        f"  \U0001f3f7\ufe0f  Archetype: {_ARCH_LABELS.get(rpt.archetype, rpt.archetype)}",
    ]
    if not rpt.findings:
        lines.append("  \u2705 All checks passed")
    else:
        if not rpt.errors:
            lines += [
                "  \u2705 Schema valid",
                "  \u2705 Indicators known",
                "  \u2705 Archetype coherent",
            ]
        lines += [f"  \u274c {f.severity.value}: {f.message}" for f in rpt.errors]
        lines += [
            f"  \u26a0\ufe0f  {f.severity.value}: {f.message}" for f in rpt.warnings
        ]
    lines.append("")
    return lines


# -- CLI ----------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Validate strategies.yaml")
    ap.add_argument("path", help="Path to strategies.yaml")
    ap.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    args = ap.parse_args(argv)
    p = Path(args.path)
    if not p.exists():
        print(f"Error: file not found: {p}", file=sys.stderr)
        return 2
    result = validate(p)
    print(result.summary())
    if result.total_errors > 0:
        return 2
    if result.total_warnings > 0 and args.strict:
        return 2
    return 1 if result.total_warnings > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
