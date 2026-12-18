#!/usr/bin/env python3
"""주도주 탐색 — 거래대금+등락률 상위 → 테마/섹터 → 주도 테마+주도주 식별.

장 시작 직후(9:15 KST) 거래대금 상위 종목을 수집하고,
테마/섹터별로 그룹핑하여 "지금 돈이 몰리는 테마"와 "그 테마의 주도주"를 자동 식별합니다.

Usage:
    cd /Users/jhwang/works/test/auto-trading
    uv run python ~/.config/opencode/skills/leading-stock-finder/scripts/leading_stock_finder.py
"""

from __future__ import annotations

import asyncio
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any, TypedDict
from zoneinfo import ZoneInfo

KST = ZoneInfo("Asia/Seoul")
logger = logging.getLogger("leading_stock_finder")

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

TOP_N_STOCKS = 30
TOP_N_THEMES = 3
TOP_N_LEADERS = 3
AMOUNT_WEIGHT = 0.6
CHANGE_WEIGHT = 0.4
KIS_BONUS = 2
MAX_TRENDING_CATEGORIES = 5
SECTOR_MAPPING_PATH = Path("config/sector_mapping.json")


# ---------------------------------------------------------------------------
# TypedDicts  [R1]
# ---------------------------------------------------------------------------


class RankInfo(TypedDict):
    """Parsed rank entry from a Toss ranking API response."""

    rank: int
    name: str
    close: int
    fluctuation_rate: float
    total_amount: int
    total_volume: int


class ScoredStock(TypedDict):
    """A stock with composite score from merged rankings."""

    ticker: str
    name: str
    close: int
    total_amount: int
    fluctuation_rate: float
    amount_rank_score: int
    change_rank_score: int
    kis_cross: bool
    composite_score: float


class ThemeGroup(TypedDict):
    """A group of stocks belonging to a theme/sector."""

    score: float
    stocks: list[ScoredStock]
    source: str


class LeadingTheme(TypedDict):
    """A top-ranked theme with its leader stocks."""

    rank: int
    theme: str
    sector_score: float
    stock_count: int
    source: str
    leaders: list[ScoredStock]


# ---------------------------------------------------------------------------
# Helpers  [R5]
# ---------------------------------------------------------------------------


def _safe_numeric(value: Any, default: int | float = 0) -> int | float:
    """Safely extract numeric value from API response field."""
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        try:
            cleaned = value.replace(",", "").replace("%", "")
            return float(cleaned) if "." in cleaned else int(cleaned)
        except ValueError:
            return default
    return default


# ---------------------------------------------------------------------------
# Toss data fetching  [O1]
# ---------------------------------------------------------------------------


async def _fetch_toss_data(
    client: Any,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Fetch amount and change rankings concurrently from Toss API."""
    amount_stocks, change_stocks = await asyncio.gather(
        client.fetch_ranking("biggest_total_amount", market="kr", duration="realtime"),
        client.fetch_ranking("heavy_soar", market="kr", duration="realtime"),
    )
    if not amount_stocks:
        logger.warning("Toss 거래대금 랭킹 응답 없음")
    else:
        logger.info("거래대금 TOP %d개 수신", len(amount_stocks))
    if not change_stocks:
        logger.warning("Toss 급등 랭킹 응답 없음")
    else:
        logger.info("급등 TOP %d개 수신", len(change_stocks))
    return amount_stocks, change_stocks


# ---------------------------------------------------------------------------
# KIS data fetching
# ---------------------------------------------------------------------------


def _create_kis_adapter() -> Any | None:
    """Create KIS adapter with separated exception handling.

    Returns None if KIS is unavailable (graceful degradation).
    """
    try:
        from src.infra.adapters.broker_client import BrokerClient
        from src.infra.config.kis_config import KISConfig

        config = KISConfig.from_env()
        broker = BrokerClient(
            app_key=config.app_key,
            app_secret=config.app_secret,
            account_no=config.account_no,
            base_url=config.base_url,
            account_code=config.account_code,
        )
        from src.infra.adapters.kis_market_data_adapter import KISMarketDataAdapter

        return KISMarketDataAdapter(client=broker)
    except ImportError:
        logger.warning("KIS module import failed — Toss 단독 진행")
        return None
    except ValueError:
        logger.warning("KIS config incomplete — skipping KIS cross-validation")
        return None
    except (OSError, ConnectionError):
        logger.warning("KIS 네트워크 실패 — Toss 단독 진행", exc_info=True)
        return None


def _fetch_kis_fluctuation_sync(
    adapter: Any,
    count: int = 30,
) -> list[dict[str, Any]]:
    """Fetch KIS fluctuation ranking (sync).

    Returns empty list on API failure — script works with Toss alone.
    """
    try:
        from src.domain.exceptions import BrokerAPIError
    except ImportError:
        BrokerAPIError = OSError  # type: ignore[misc, assignment]  # noqa: N806

    try:
        result = adapter.get_fluctuation_ranking(count=count, direction="up")
        logger.info("KIS 등락률 랭킹 수신: %d개", len(result))
        return result
    except (BrokerAPIError, OSError, ConnectionError) as exc:
        logger.warning("KIS 등락률 API 조회 실패: %s", exc)
        return []


async def _fetch_kis_data(
    adapter: Any | None,
    count: int = 30,
) -> list[dict[str, Any]]:
    """Fetch KIS fluctuation ranking (async wrapper).

    Returns empty list when adapter is None (KIS unavailable).
    """
    if adapter is None:
        return []
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(None, _fetch_kis_fluctuation_sync, adapter, count)


# ---------------------------------------------------------------------------
# Toss theme fetching  [O2]
# ---------------------------------------------------------------------------


async def _fetch_trending_themes(client: Any) -> list[dict[str, Any]]:
    """Fetch trending TICS categories from Toss."""
    categories = await client.fetch_trending_categories(market="kr")
    if not categories:
        logger.warning("Toss 트렌딩 카테고리 응답 없음")
    else:
        logger.info("트렌딩 카테고리 %d개 수신", len(categories))
    return categories


# ---------------------------------------------------------------------------
# Scoring  [R2] [R5] [O3]
# ---------------------------------------------------------------------------


def _build_rank_map(
    products: list[dict[str, Any]],
    extract_ticker: Any,
    limit: int = TOP_N_STOCKS,
) -> dict[str, RankInfo]:
    """Build ticker -> RankInfo map from TOP N products."""
    result: dict[str, RankInfo] = {}
    for rank_idx, product in enumerate(products[:limit], 1):
        product_code = product.get("productCode", "")
        ticker = extract_ticker(product_code)
        if ticker is None:
            continue
        result[ticker] = RankInfo(
            rank=rank_idx,
            name=product.get("name", ""),
            close=int(_safe_numeric(product.get("close", 0))),
            fluctuation_rate=float(_safe_numeric(product.get("fluctuationRate", 0.0))),
            total_amount=int(_safe_numeric(product.get("totalAmount", 0))),
            total_volume=int(_safe_numeric(product.get("totalVolume", 0))),
        )
    return result


def _extract_kis_tickers(kis_fluctuation: list[dict[str, Any]]) -> set[str]:
    """Extract ticker set from KIS fluctuation data."""
    return {item["symbol"] for item in kis_fluctuation if item.get("symbol")}


def _score_single_stock(
    ticker: str,
    amount_info: RankInfo | None,
    change_info: RankInfo | None,
    kis_tickers: set[str],
) -> ScoredStock | None:
    """Compute composite score for a single stock."""
    amount_rank_score = max(TOP_N_STOCKS + 1 - amount_info["rank"], 1) if amount_info else 0
    change_rank_score = max(TOP_N_STOCKS + 1 - change_info["rank"], 1) if change_info else 0

    if ticker in kis_tickers and change_rank_score > 0:
        change_rank_score += KIS_BONUS

    composite = amount_rank_score * AMOUNT_WEIGHT + change_rank_score * CHANGE_WEIGHT

    if amount_info is None and change_info is None:
        return None

    name = (amount_info or {}).get("name") or (change_info or {}).get("name", ticker)  # type: ignore[union-attr]
    close = (amount_info or {}).get("close") or (change_info or {}).get("close", 0)  # type: ignore[union-attr]
    total_amount = (
        (amount_info or {}).get("total_amount", 0)  # type: ignore[union-attr]
        or (change_info or {}).get("total_amount", 0)  # type: ignore[union-attr]
    )
    fluctuation_rate = (change_info or {}).get("fluctuation_rate") or (  # type: ignore[union-attr]
        amount_info or {}
    ).get("fluctuation_rate", 0.0)

    return ScoredStock(
        ticker=ticker,
        name=name,
        close=close,
        total_amount=total_amount,
        fluctuation_rate=fluctuation_rate,
        amount_rank_score=amount_rank_score,
        change_rank_score=change_rank_score,
        kis_cross=ticker in kis_tickers,
        composite_score=composite,
    )


def _merge_and_score(
    amount_stocks: list[dict[str, Any]],
    change_stocks: list[dict[str, Any]],
    kis_fluctuation: list[dict[str, Any]],
) -> list[ScoredStock]:
    """Merge amount + change rankings, compute composite score.

    Slices each ranking to TOP_N_STOCKS before scoring.
    Final result is capped to TOP_N_STOCKS.  [R2]
    """
    from src.infra.adapters.toss_api_client import TossApiClient

    amount_map = _build_rank_map(amount_stocks, TossApiClient.extract_ticker)
    change_map = _build_rank_map(change_stocks, TossApiClient.extract_ticker)
    kis_tickers = _extract_kis_tickers(kis_fluctuation)

    all_tickers = set(amount_map) | set(change_map)
    scored: list[ScoredStock] = []

    for ticker in all_tickers:
        entry = _score_single_stock(
            ticker,
            amount_map.get(ticker),
            change_map.get(ticker),
            kis_tickers,
        )
        if entry is not None:
            scored.append(entry)

    scored.sort(key=lambda x: (-x["composite_score"], x["ticker"]))  # [O3]
    return scored[:TOP_N_STOCKS]  # [R2]


# ---------------------------------------------------------------------------
# Theme/Sector mapping  [R3] [R7] [O2]
# ---------------------------------------------------------------------------


def _load_sector_mapping(path: Path = SECTOR_MAPPING_PATH) -> dict[str, str]:
    """Load sector_mapping.json as ticker -> sector name mapping.

    Validates JSON structure before use.  [R7]
    """
    if not path.exists():
        logger.warning("sector_mapping.json 없음: %s", path)
        return {}

    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        logger.warning("sector_mapping.json 파싱 실패", exc_info=True)
        return {}

    if not isinstance(raw, dict) or "sectors" not in raw:
        logger.warning("sector_mapping.json 스키마 불일치: 'sectors' 키 없음")
        return {}

    sectors = raw["sectors"]
    if not isinstance(sectors, dict):
        logger.warning("sector_mapping.json 스키마 불일치: 'sectors'가 dict 아님")
        return {}

    result: dict[str, str] = {}
    for sector_name, tickers in sectors.items():
        if not isinstance(tickers, list):
            continue
        for ticker in tickers:
            if isinstance(ticker, str):
                result[ticker] = sector_name

    logger.info(
        "sector_mapping.json 로드: %d개 종목 → %d개 섹터",
        len(result),
        len(sectors),
    )
    return result


def _resort_theme_stocks(theme_groups: dict[str, ThemeGroup]) -> None:
    """Re-sort each theme's stocks by composite_score descending.  [R3]"""
    for group in theme_groups.values():
        group["stocks"].sort(key=lambda x: (-x["composite_score"], x["ticker"]))


async def _map_toss_themes(
    client: Any,
    scored_ticker_set: set[str],
    scored_by_ticker: dict[str, ScoredStock],
    assigned: set[str],
    theme_groups: dict[str, ThemeGroup],
) -> None:
    """Phase 1: Map stocks to Toss trending categories.  [O2]"""
    from src.infra.adapters.toss_api_client import TossApiClient

    categories = await _fetch_trending_themes(client)
    top_cats = categories[:MAX_TRENDING_CATEGORIES]

    valid_ids = [str(c.get("ticsId", "")) for c in top_cats if c.get("ticsId")]
    titles = {
        str(c.get("ticsId", "")): c.get("title", f"테마_{c.get('ticsId')}")
        for c in top_cats
        if c.get("ticsId")
    }

    all_cat_stocks = await asyncio.gather(
        *[client.fetch_category_stocks(tics_id=tid) for tid in valid_ids],
    )

    for tics_id, cat_stocks in zip(valid_ids, all_cat_stocks, strict=True):
        theme_name = titles[tics_id]
        matched: list[ScoredStock] = []
        for cs in cat_stocks:
            product_code = cs.get("productCode", "")
            ticker = TossApiClient.extract_ticker(product_code)
            if ticker and ticker in scored_ticker_set and ticker not in assigned:
                matched.append(scored_by_ticker[ticker])
                assigned.add(ticker)

        if matched:
            theme_groups[theme_name] = ThemeGroup(
                score=sum(s["composite_score"] for s in matched),
                stocks=sorted(matched, key=lambda x: (-x["composite_score"], x["ticker"])),
                source="toss",
            )


def _map_sector_fallback(
    scored_stocks: list[ScoredStock],
    sector_map: dict[str, str],
    assigned: set[str],
    theme_groups: dict[str, ThemeGroup],
) -> None:
    """Phase 2: Map unmapped stocks via sector_mapping.json."""
    sector_buckets: dict[str, list[ScoredStock]] = {}

    for stock in scored_stocks:
        ticker = stock["ticker"]
        if ticker in assigned:
            continue
        sector = sector_map.get(ticker)
        if sector:
            sector_buckets.setdefault(sector, []).append(stock)
            assigned.add(ticker)

    for sector_name, stocks in sector_buckets.items():
        if sector_name in theme_groups:
            theme_groups[sector_name]["stocks"].extend(stocks)
            theme_groups[sector_name]["score"] += sum(s["composite_score"] for s in stocks)
        else:
            theme_groups[sector_name] = ThemeGroup(
                score=sum(s["composite_score"] for s in stocks),
                stocks=sorted(stocks, key=lambda x: (-x["composite_score"], x["ticker"])),
                source="mapping",
            )


def _map_remaining(
    scored_stocks: list[ScoredStock],
    assigned: set[str],
    theme_groups: dict[str, ThemeGroup],
) -> None:
    """Phase 3: Group unmapped stocks as '기타'."""
    unmapped = [s for s in scored_stocks if s["ticker"] not in assigned]
    if unmapped:
        theme_groups["기타"] = ThemeGroup(
            score=sum(s["composite_score"] for s in unmapped),
            stocks=sorted(unmapped, key=lambda x: (-x["composite_score"], x["ticker"])),
            source="기타",
        )


async def _map_to_themes(
    client: Any,
    scored_stocks: list[ScoredStock],
    sector_mapping_path: Path = SECTOR_MAPPING_PATH,
) -> dict[str, ThemeGroup]:
    """Map scored stocks to themes/sectors via Toss + sector_mapping fallback."""
    scored_ticker_set = {s["ticker"] for s in scored_stocks}
    scored_by_ticker: dict[str, ScoredStock] = {s["ticker"]: s for s in scored_stocks}
    assigned: set[str] = set()
    theme_groups: dict[str, ThemeGroup] = {}

    await _map_toss_themes(
        client,
        scored_ticker_set,
        scored_by_ticker,
        assigned,
        theme_groups,
    )

    sector_map = _load_sector_mapping(sector_mapping_path)
    _map_sector_fallback(scored_stocks, sector_map, assigned, theme_groups)
    _resort_theme_stocks(theme_groups)  # [R3]
    _map_remaining(scored_stocks, assigned, theme_groups)

    return theme_groups


# ---------------------------------------------------------------------------
# Leader selection
# ---------------------------------------------------------------------------


def _select_leaders(
    theme_groups: dict[str, ThemeGroup],
) -> list[LeadingTheme]:
    """Select top themes by sector_score, top leaders per theme."""
    sorted_themes = sorted(
        theme_groups.items(),
        key=lambda kv: -kv[1]["score"],
    )

    result: list[LeadingTheme] = []
    for rank_idx, (theme_name, group) in enumerate(sorted_themes[:TOP_N_THEMES], 1):
        leaders = list(group["stocks"][:TOP_N_LEADERS])
        result.append(
            LeadingTheme(
                rank=rank_idx,
                theme=theme_name,
                sector_score=group["score"],
                stock_count=len(group["stocks"]),
                source=group["source"],
                leaders=leaders,
            )
        )

    return result


# ---------------------------------------------------------------------------
# Report generation — formatting helpers  [R6]
# ---------------------------------------------------------------------------


def _escape_md_cell(text: str) -> str:
    """Escape pipe characters for Markdown table cells."""
    return text.replace("|", "\\|")


def _toss_link(ticker: str, name: str) -> str:
    """Generate Toss invest Markdown link."""
    safe_name = _escape_md_cell(name)
    return f"[{safe_name}](https://www.tossinvest.com/stocks/{ticker})"


def _toss_link_with_code(ticker: str, name: str) -> str:
    """Generate Toss invest Markdown link with ticker code."""
    safe_name = _escape_md_cell(name)
    return f"[{safe_name}({ticker})](https://www.tossinvest.com/stocks/{ticker})"


def _fmt_amount(amount: float | int) -> str:
    """Format trading amount in 억원."""
    eok = amount / 1_0000_0000
    if abs(eok) >= 1:
        return f"{eok:,.0f}억"
    return f"{eok:,.1f}억"


def _fmt_pct(rate: float) -> str:
    """Format percentage with sign."""
    if rate > 0:
        return f"+{rate:.1f}%"
    return f"{rate:.1f}%"


def _fmt_score(score: float) -> str:
    """Format composite score."""
    return f"{score:.1f}"


def _stock_row(stock: ScoredStock, *, with_code: bool = True) -> str:
    """Render a single stock as Markdown table cells (no leading/trailing pipe)."""
    ticker, name = stock["ticker"], stock["name"]
    link = _toss_link_with_code(ticker, name) if with_code else _toss_link(ticker, name)
    close = f"{stock['close']:,}" if stock["close"] else "-"
    pct = _fmt_pct(stock["fluctuation_rate"])
    amt = _fmt_amount(stock["total_amount"]) if stock["total_amount"] else "-"
    sc = _fmt_score(stock["composite_score"])
    return f"{link} | {close} | {pct} | {amt} | {sc}"


# ---------------------------------------------------------------------------
# Report generation — sections
# ---------------------------------------------------------------------------


def _append_summary_section(
    lines: list[str],
    leading_themes: list[LeadingTheme],
) -> None:
    """Section 1: 핵심 요약 — 주도 테마 + 각 테마 주도주."""
    lines.append("## 핵심 요약")
    lines.append("")

    if not leading_themes:
        lines.append("_주도 테마 식별 불가 (데이터 부족)_")
        lines.append("")
        return

    for theme in leading_themes:
        name = _escape_md_cell(theme["theme"])
        lines.append(
            f"### {theme['rank']}위: {name} "
            f"(섹터점수 {_fmt_score(theme['sector_score'])}, "
            f"{theme['stock_count']}개 종목, {theme['source']})"
        )
        lines.append("")

        if theme["leaders"]:
            lines.append("| 주도주 | 현재가 | 등락률 | 거래대금 | 점수 |")
            lines.append("|--------|-------:|-------:|--------:|-----:|")
            for leader in theme["leaders"]:
                lines.append(f"| {_stock_row(leader)} |")
        else:
            lines.append("_주도주 없음_")

        lines.append("")


def _append_leader_details(
    lines: list[str],
    leading_themes: list[LeadingTheme],
    theme_groups: dict[str, ThemeGroup],
) -> None:
    """Section 2: 주도주 상세 — 테마별 전체 종목."""
    lines.append("## 주도 테마 상세")
    lines.append("")

    for theme in leading_themes:
        name = _escape_md_cell(theme["theme"])
        group = theme_groups.get(theme["theme"])
        all_stocks = group["stocks"] if group else theme["leaders"]

        lines.append(f"### {name}")
        lines.append("")
        lines.append("| # | 종목 | 현재가 | 등락률 | 거래대금 | 복합점수 |")
        lines.append("|--:|------|-------:|-------:|--------:|--------:|")

        for idx, stock in enumerate(all_stocks, 1):
            lines.append(f"| {idx} | {_stock_row(stock)} |")

        lines.append("")


def _append_full_ranking(
    lines: list[str],
    scored_stocks: list[ScoredStock],
    theme_groups: dict[str, ThemeGroup],
) -> None:
    """Section 3: 복합 스코어 상위 전체."""
    lines.append("## 복합 스코어 상위 전체")
    lines.append("")
    lines.append("| # | 종목 | 현재가 | 등락률 | 거래대금 | 복합점수 | 테마 |")
    lines.append("|--:|------|-------:|-------:|--------:|--------:|------|")

    ticker_to_theme = _build_ticker_to_theme(theme_groups)

    for idx, stock in enumerate(scored_stocks, 1):
        row = _stock_row(stock, with_code=False)
        theme = _escape_md_cell(ticker_to_theme.get(stock["ticker"], "-"))
        lines.append(f"| {idx} | {row} | {theme} |")

    lines.append("")


def _build_ticker_to_theme(
    theme_groups: dict[str, ThemeGroup],
) -> dict[str, str]:
    """Build a reverse map: ticker -> theme name."""
    result: dict[str, str] = {}
    for theme_name, group in theme_groups.items():
        for stock in group["stocks"]:
            result[stock["ticker"]] = theme_name
    return result


# ---------------------------------------------------------------------------
# Report generation — main
# ---------------------------------------------------------------------------


def _build_report(
    *,
    report_date: str,
    time_label: str,
    now: datetime,
    leading_themes: list[LeadingTheme],
    scored_stocks: list[ScoredStock],
    theme_groups: dict[str, ThemeGroup],
    data_source: str,
) -> str:
    """Generate full Markdown report with Toss stock links."""
    lines: list[str] = []

    lines.append(f"# 주도주 분석 — {report_date} {time_label}")
    lines.append("")
    lines.append(f"> 데이터: {data_source} | 업데이트: {now.strftime('%H:%M')} KST")
    lines.append("")

    _append_summary_section(lines, leading_themes)
    _append_leader_details(lines, leading_themes, theme_groups)
    _append_full_ranking(lines, scored_stocks, theme_groups)

    lines.append("---")
    lines.append(f"_생성: {now.strftime('%Y-%m-%d %H:%M:%S')} KST | leading-stock-finder skill_")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# DB persistence
# ---------------------------------------------------------------------------


async def _save_report(
    report_date: str,
    time_label: str,
    report_md: str,
    db_url: str | None = None,
) -> None:
    """Save report to PostgreSQL analysis_reports."""
    from sqlalchemy.exc import SQLAlchemyError

    from src.infra.db.async_analysis_report_store import AsyncAnalysisReportStore
    from src.infra.db.engine_factory import create_engine_from_url

    engine = create_engine_from_url(db_url) if db_url else create_engine_from_url()
    store = AsyncAnalysisReportStore(engine)

    try:
        await store.init_db()
        row_id = await store.save_report(
            report_date=report_date,
            strategy="",
            title=f"주도주 분석 ({report_date} {time_label})",
            content=report_md,
            report_type="leading_stock_finder",
        )
        logger.info("리포트 저장 완료 → analysis_reports (id=%d)", row_id)
    except (OSError, ConnectionError, SQLAlchemyError) as exc:
        logger.error("DB 저장 실패 (connection): %s", exc)
    except ValueError as exc:
        logger.error("DB 저장 실패 (설정 오류): %s", exc)
    finally:
        await engine.dispose()


# ---------------------------------------------------------------------------
# Orchestration  [R8] [O4]
# ---------------------------------------------------------------------------


def _log_leading_themes(leading_themes: list[LeadingTheme]) -> None:
    """Log identified leading themes and their leaders."""
    for theme in leading_themes:
        leaders_str = ", ".join(ld["name"] for ld in theme["leaders"])
        logger.info(
            "주도 테마 #%d: %s (점수 %.1f) → %s",
            theme["rank"],
            theme["theme"],
            theme["sector_score"],
            leaders_str,
        )


def _compute_kis_overlap(
    scored_stocks: list[ScoredStock],
    kis_fluctuation: list[dict[str, Any]],
) -> bool:
    """Check whether KIS data actually contributed to scored results."""
    if not kis_fluctuation:
        return False
    return any(s["kis_cross"] for s in scored_stocks)


async def _collect_and_score(
    toss_client: Any,
    kis_adapter: Any | None,
) -> tuple[list[ScoredStock], list[dict[str, Any]]] | None:
    """Fetch data from Toss/KIS and compute composite scores.

    Returns (scored_stocks, kis_raw), or None when data is insufficient.
    """
    amount_stocks, change_stocks = await _fetch_toss_data(toss_client)
    kis_fluctuation = await _fetch_kis_data(kis_adapter)

    if not amount_stocks and not change_stocks:
        logger.error("Toss 거래대금/급등 랭킹 모두 비어있음 — 분석 중단")
        return None

    scored_stocks = _merge_and_score(amount_stocks, change_stocks, kis_fluctuation)
    logger.info("스코어링 완료: %d개 종목", len(scored_stocks))

    if not scored_stocks:
        logger.error("스코어링 결과 0건 — 분석 중단")
        return None

    return scored_stocks, kis_fluctuation


async def run(
    toss_client: Any,
    kis_adapter: Any | None = None,
    sector_mapping_path: Path = SECTOR_MAPPING_PATH,
    db_url: str | None = None,
    *,
    verbose: bool = True,
) -> str:
    """Orchestrate the full leading-stock-finder pipeline.

    Returns generated Markdown report string, or empty string on insufficient data.
    Set *verbose=False* to suppress stdout output.
    """
    now = datetime.now(KST)
    report_date = now.strftime("%Y-%m-%d")
    time_label = now.strftime("%H:%M")
    logger.info("주도주 탐색 시작 (%s %s)", report_date, time_label)

    result = await _collect_and_score(toss_client, kis_adapter)
    if result is None:
        return ""
    scored_stocks, kis_raw = result

    theme_groups = await _map_to_themes(
        toss_client,
        scored_stocks,
        sector_mapping_path,
    )
    logger.info("테마 매핑 완료: %d개 테마", len(theme_groups))

    leading_themes = _select_leaders(theme_groups)
    _log_leading_themes(leading_themes)

    kis_used = _compute_kis_overlap(scored_stocks, kis_raw)
    report_md = _build_report(
        report_date=report_date,
        time_label=time_label,
        now=now,
        leading_themes=leading_themes,
        scored_stocks=scored_stocks,
        theme_groups=theme_groups,
        data_source="Toss+KIS" if kis_used else "Toss only",
    )
    if verbose:
        print(report_md)

    await _save_report(report_date, time_label, report_md, db_url)
    return report_md


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------


async def main() -> None:
    """CLI entry point — wiring only."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(name)s %(levelname)s %(message)s",
    )

    from src.infra.adapters.toss_api_client import TossApiClient

    toss_client = TossApiClient(max_concurrent=5)
    kis_adapter = _create_kis_adapter()

    try:
        await run(
            toss_client=toss_client,
            kis_adapter=kis_adapter,
            sector_mapping_path=SECTOR_MAPPING_PATH,
        )
    finally:
        await toss_client.close()
        if kis_adapter is not None:
            try:
                kis_adapter.close()
            except (OSError, AttributeError):
                logger.debug("KIS adapter close failed", exc_info=True)


if __name__ == "__main__":
    asyncio.run(main())
