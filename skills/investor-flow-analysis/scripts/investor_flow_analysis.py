#!/usr/bin/env python3
"""투자자별 매매동향 분석 — 외국인+기관+금융투자 동시 순매수 종목 탐색.

Toss Securities API를 활용하여 외국인, 기관, 금융투자(증권사)가
동시에 순매수하고 있는 종목을 식별하고 Markdown 리포트를 생성합니다.

Usage:
    cd /Users/jhwang/works/test/auto-trading
    uv run python ~/.config/opencode/skills/investor-flow-analysis/scripts/investor_flow_analysis.py
"""

from __future__ import annotations

import asyncio
import logging
import sys
from datetime import datetime
from typing import Any
from zoneinfo import ZoneInfo

KST = ZoneInfo("Asia/Seoul")
logger = logging.getLogger("investor_flow_analysis")


# ---------------------------------------------------------------------------
# Data fetching
# ---------------------------------------------------------------------------


async def _fetch_trends(client: Any, size: int = 30) -> dict[str, Any]:
    """Fetch investor trends from Toss API."""
    trends = await client.fetch_investor_trends(size=size)
    if not trends:
        logger.error("Toss investor trends API 응답 없음")
        sys.exit(1)
    return trends


def _extract_stock_map(
    stocks: list[dict[str, Any]],
    extract_ticker: Any,
) -> dict[str, dict[str, Any]]:
    """Build ticker → {name, amount} map from Toss buyStocks/sellStocks list."""
    result: dict[str, dict[str, Any]] = {}
    for stock in stocks:
        ticker = extract_ticker(stock.get("stockCode", ""))
        if ticker is None:
            continue
        result[ticker] = {
            "name": stock.get("name") or stock.get("stockName", ""),
            "amount": stock.get("amount", 0),
        }
    return result


async def _fetch_detail_for_ticker(
    client: Any,
    ticker: str,
    name: str,
    is_in_both: bool,
) -> dict[str, Any] | None:
    """Fetch per-stock trading trend detail. Returns None on failure."""
    try:
        resp = await client.fetch_trading_trend(product_code=f"A{ticker}", size=1)
        if not resp.items:
            return None

        raw = resp.items[0].raw_payload
        return {
            "ticker": ticker,
            "name": name,
            "foreign_net": raw.get("netForeignerBuyVolume", 0) or 0,
            "inst_net": raw.get("netInstitutionBuyVolume", 0) or 0,
            "fin_inv_net": raw.get("netFinancialInvestmentBuyVolume", 0) or 0,
            "pension_net": raw.get("netPensionFundBuyVolume", 0) or 0,
            "insurance_net": raw.get("netInsuranceBuyVolume", 0) or 0,
            "trust_net": raw.get("netTrustBuyVolume", 0) or 0,
            "bank_net": raw.get("netBankBuyVolume", 0) or 0,
            "foreign_amount": 0,
            "inst_amount": 0,
            "in_both": is_in_both,
            "close": raw.get("close", 0) or 0,
            "in_market_time": raw.get("inMarketTime", False),
        }
    except Exception:
        logger.warning("종목 %s 세부 데이터 조회 실패", ticker, exc_info=True)
        return None


async def _fetch_all_details(
    client: Any,
    all_candidates: list[str],
    both_tickers: set[str],
    foreign_map: dict[str, dict[str, Any]],
    inst_map: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    """Fetch trading trend details for all candidate tickers."""
    results: list[dict[str, Any]] = []

    for ticker in all_candidates:
        name = foreign_map.get(ticker, inst_map.get(ticker, {})).get("name", ticker)
        detail = await _fetch_detail_for_ticker(
            client,
            ticker,
            name,
            is_in_both=ticker in both_tickers,
        )
        if detail is not None:
            detail["foreign_amount"] = foreign_map.get(ticker, {}).get("amount", 0)
            detail["inst_amount"] = inst_map.get(ticker, {}).get("amount", 0)
            results.append(detail)

    return results


# ---------------------------------------------------------------------------
# Filtering
# ---------------------------------------------------------------------------


def _find_triple_buy(detail_results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Filter stocks where foreign + institution + financial investment all positive."""
    return [
        r
        for r in detail_results
        if r["foreign_net"] > 0 and r["inst_net"] > 0 and r["fin_inv_net"] > 0
    ]


# ---------------------------------------------------------------------------
# Report generation
# ---------------------------------------------------------------------------


def _toss_link(ticker: str, name: str) -> str:
    """Generate a Toss invest link in Markdown."""
    return f"[{name}](https://www.tossinvest.com/stocks/{ticker})"


def _fmt_eok(amount: float | int) -> str:
    """Format amount in 억원."""
    eok = amount / 1_0000_0000
    if abs(eok) >= 1:
        return f"{eok:,.0f}억"
    return f"{eok:,.1f}억"


def _fmt_qty(qty: int) -> str:
    """Format quantity with +/- sign."""
    if qty > 0:
        return f"+{qty:,}"
    if qty < 0:
        return f"{qty:,}"
    return "0"


def _generate_report(
    *,
    report_date: str,
    now: datetime,
    both_tickers: list[str],
    foreign_map: dict[str, dict[str, Any]],
    inst_map: dict[str, dict[str, Any]],
    detail_results: list[dict[str, Any]],
    triple_buy: list[dict[str, Any]],
) -> str:
    """Generate a Markdown report from analysis results."""
    lines: list[str] = []

    # Header
    lines.append("# 투자자별 매매동향 분석")
    lines.append("")
    lines.append(
        f"> **{report_date}** | 데이터 출처: Toss Securities API"
        f" | 업데이트: {now.strftime('%H:%M')} KST"
    )
    lines.append("")

    # Section 1: Foreign + Institution overlap
    _append_overlap_section(lines, both_tickers, foreign_map, inst_map)

    # Section 2: Triple buy
    _append_triple_buy_section(lines, triple_buy, detail_results)

    # Section 3: Detail table
    _append_detail_section(lines, detail_results)

    # Section 4: Top foreign buys
    _append_top_n_section(
        lines,
        title="외국인 순매수 TOP 10",
        detail_results=detail_results,
        sort_key="foreign_net",
        top_n=10,
    )

    # Section 5: Top institution buys
    _append_top_n_section(
        lines,
        title="기관 순매수 TOP 10",
        detail_results=detail_results,
        sort_key="inst_net",
        top_n=10,
    )

    # Footer
    lines.append("---")
    lines.append(
        f"_Generated at {now.strftime('%Y-%m-%d %H:%M:%S')} KST"
        " by investor-flow-analysis skill_"
    )

    return "\n".join(lines)


def _append_overlap_section(
    lines: list[str],
    both_tickers: list[str],
    foreign_map: dict[str, dict[str, Any]],
    inst_map: dict[str, dict[str, Any]],
) -> None:
    """Append the foreign + institution overlap section."""
    lines.append(f"## 외국인 + 기관 동시 순매수 ({len(both_tickers)}개)")
    lines.append("")

    if both_tickers:
        lines.append("| 종목 | 외국인 순매수 | 기관 순매수 |")
        lines.append("|------|------------:|----------:|")
        for ticker in both_tickers:
            fi = foreign_map[ticker]
            ii = inst_map[ticker]
            link = _toss_link(ticker, fi["name"])
            lines.append(f"| {link} | {_fmt_eok(fi['amount'])} | {_fmt_eok(ii['amount'])} |")
    else:
        lines.append("_해당 종목 없음_")

    lines.append("")


def _append_triple_buy_section(
    lines: list[str],
    triple_buy: list[dict[str, Any]],
    detail_results: list[dict[str, Any]],
) -> None:
    """Append the triple-buy (foreign + institution + financial investment) section."""
    lines.append(
        f"## 외국인 + 기관 + 금융투자 3자 동시 순매수 ({len(triple_buy)}개)"
    )
    lines.append("")

    if triple_buy:
        lines.append("| 종목 | 외국인 | 기관 | 금융투자 |")
        lines.append("|------|-------:|-----:|--------:|")
        for r in sorted(triple_buy, key=lambda x: -x["foreign_net"]):
            link = _toss_link(r["ticker"], r["name"])
            lines.append(
                f"| {link} | {_fmt_qty(r['foreign_net'])}"
                f" | {_fmt_qty(r['inst_net'])}"
                f" | {_fmt_qty(r['fin_inv_net'])} |"
            )
    else:
        in_market = any(r.get("in_market_time") for r in detail_results)
        if in_market:
            lines.append(
                "> 장중에는 금융투자(증권사) 세부 데이터가 0으로 표시됩니다."
                " 장마감 후(15:35 이후) 확정됩니다."
            )
        else:
            lines.append("_해당 종목 없음_")

    lines.append("")


def _append_detail_section(
    lines: list[str],
    detail_results: list[dict[str, Any]],
) -> None:
    """Append the full detail table for all candidates."""
    lines.append(f"## 세부 투자자 데이터 ({len(detail_results)}개 종목)")
    lines.append("")
    lines.append("| 종목 | 외국인 | 기관 | 금융투자 | 연기금 | 보험 | 투신 | 은행 |")
    lines.append("|------|-------:|-----:|--------:|------:|----:|-----:|----:|")

    sorted_results = sorted(
        detail_results,
        key=lambda x: (-int(x["in_both"]), -x["foreign_net"]),
    )
    for r in sorted_results:
        marker = "[동시] " if r["in_both"] else ""
        link = _toss_link(r["ticker"], f"{marker}{r['name']}")
        lines.append(
            f"| {link}"
            f" | {_fmt_qty(r['foreign_net'])}"
            f" | {_fmt_qty(r['inst_net'])}"
            f" | {_fmt_qty(r['fin_inv_net'])}"
            f" | {_fmt_qty(r['pension_net'])}"
            f" | {_fmt_qty(r['insurance_net'])}"
            f" | {_fmt_qty(r['trust_net'])}"
            f" | {_fmt_qty(r['bank_net'])} |"
        )

    lines.append("")


def _append_top_n_section(
    lines: list[str],
    *,
    title: str,
    detail_results: list[dict[str, Any]],
    sort_key: str,
    top_n: int,
) -> None:
    """Append a TOP N ranking section."""
    sorted_items = sorted(detail_results, key=lambda x: -x[sort_key])[:top_n]
    lines.append(f"## {title}")
    lines.append("")
    lines.append("| # | 종목 | 순매수(주) |")
    lines.append("|--:|------|----------:|")
    for i, r in enumerate(sorted_items, 1):
        link = _toss_link(r["ticker"], r["name"])
        lines.append(f"| {i} | {link} | {_fmt_qty(r[sort_key])} |")
    lines.append("")


# ---------------------------------------------------------------------------
# DB persistence
# ---------------------------------------------------------------------------


async def _save_report_to_db(report_date: str, report_md: str) -> None:
    """Save the generated report to PostgreSQL analysis_reports table."""
    from src.infra.db.async_analysis_report_store import AsyncAnalysisReportStore
    from src.infra.db.engine_factory import create_engine_from_url

    engine = create_engine_from_url()
    store = AsyncAnalysisReportStore(engine)

    try:
        await store.init_db()
        row_id = await store.save_report(
            report_date=report_date,
            strategy="",
            title=f"투자자별 매매동향 분석 ({report_date})",
            content=report_md,
            report_type="daily",
        )
        logger.info("리포트 저장 완료 → analysis_reports (id=%d)", row_id)
    except Exception:
        logger.error("DB 저장 실패", exc_info=True)
    finally:
        await engine.dispose()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


async def main() -> None:
    """Main entry point."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(name)s %(levelname)s %(message)s",
    )

    now = datetime.now(KST)
    report_date = now.strftime("%Y-%m-%d")
    logger.info("투자자별 매매동향 분석 시작 (%s)", report_date)

    from src.infra.adapters.toss_api_client import TossApiClient

    client = TossApiClient(max_concurrent=5)

    try:
        # Step 1: Fetch investor trends (top 30 foreign + institution buy)
        trends = await _fetch_trends(client, size=30)

        foreign_buys = trends.get("foreigner", {}).get("buyStocks", [])
        inst_buys = trends.get("institution", {}).get("buyStocks", [])

        foreign_map = _extract_stock_map(foreign_buys, TossApiClient.extract_ticker)
        inst_map = _extract_stock_map(inst_buys, TossApiClient.extract_ticker)

        logger.info(
            "외국인 매수 %d개, 기관 매수 %d개",
            len(foreign_map),
            len(inst_map),
        )

        # Step 2: Find intersection (foreign + institution both buying)
        both_set = set(foreign_map) & set(inst_map)
        both_tickers = sorted(
            both_set,
            key=lambda t: foreign_map[t]["amount"],
            reverse=True,
        )
        logger.info("외국인+기관 동시 매수: %d개", len(both_tickers))

        # Step 3: Fetch per-stock detail for all candidates
        all_candidates = sorted(set(foreign_map) | set(inst_map))
        detail_results = await _fetch_all_details(
            client, all_candidates, both_set, foreign_map, inst_map
        )

        # Step 4: Filter triple-buy
        triple_buy = _find_triple_buy(detail_results)
        logger.info("3자 동시 순매수: %d개", len(triple_buy))

        # Step 5: Generate markdown report
        report_md = _generate_report(
            report_date=report_date,
            now=now,
            both_tickers=both_tickers,
            foreign_map=foreign_map,
            inst_map=inst_map,
            detail_results=detail_results,
            triple_buy=triple_buy,
        )

        # Print to stdout
        print(report_md)

        # Step 6: Save to dashboard DB
        await _save_report_to_db(report_date, report_md)

    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())
