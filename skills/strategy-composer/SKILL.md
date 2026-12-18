---
name: strategy-composer
description: "Composes, edits, and reviews trading strategies for the auto-trading system, covering screening, entry, exit, and risk conditions built from predefined indicators and operators, and enforcing one archetype per strategy. Use when creating or modifying a strategy definition or checking it against the guardrails."
---

# Strategy Composer

## Contents

- When to Use — situations for this skill
- Core Rule: ONE Strategy = ONE Archetype — single-archetype coherence rule
- Quick Workflow — steps to compose a strategy
- Guardrails — HARD BLOCKS — forbidden combinations
- Guardrails — WARNINGS — risky but allowed combinations
- Common Mistakes — frequent errors
- References — references/schema-reference.md (strategy schema), strategy-archetypes.md (archetype definitions), compatibility-matrix.md (indicator/operator compatibility), scripts/validate_strategy.py (validator)

`config/strategies.yaml` 전략 작성 레퍼런스. 각 전략은 **하나의 아키타입**만 따라야 합니다.

## When to Use

- 새 전략 작성 또는 기존 전략 수정
- 전략 YAML 리뷰 (정합성, 아키타입 일관성)
- 아키타입 선택 및 파라미터 튜닝

## Core Rule: ONE Strategy = ONE Archetype

❌ 하이브리드 금지. 추세추종 스크리너 + 평균회귀 진입 = 아키타입 충돌.
각 전략은 `references/strategy-archetypes.md`의 16개 아키타입 중 **정확히 하나**를 따릅니다.

## Quick Workflow

1. **아키타입 선택** → `references/strategy-archetypes.md`
2. **timeframe + data_source** 결정 (예: D/pykrx 또는 5/kis_websocket — timeframe으로 intraday/swing 판별)
3. **스크리너 작성** — 아키타입에 맞는 pre-filter (진입보다 느슨하게)
4. **진입 신호 작성** — 아키타입 전용 조건 (AND 또는 scoring)
5. **청산 조건 작성** — 아키타입 호환 exit (`references/compatibility-matrix.md` 참조)
6. **리스크 파라미터** — 아키타입별 SL/TP/trailing 범위 준수
7. **검증** — 호환성 매트릭스 + 가드레일 체크

## Guardrails — HARD BLOCKS (절대 금지)

- ❌ 아키타입 혼합: 추세추종 스크리너 + 평균회귀 진입
- ❌ Intraday timeframe (5/15/30/60) + `eod_exit`/`max_hold` 없음 (무한 보유 위험)
- ❌ `direction: both` on KRX (리테일 숏 불가)
- ❌ `type: scoring` + 일반 AND 조건 혼합 (같은 entry 블록)
- ❌ `risk.stop_loss_pct ≠ exit.stop_loss.pct` 불일치
- ❌ `disabled_gates`에 `kill_switch` 또는 `position_exists` 포함
- ❌ 스윙 전략 `stop_loss_pct < 5%` (whipsaw trap)
- ❌ 인트라데이 `stop_loss_pct > 5%` (과도한 손실)
- ❌ 전략별 `capital_pct` 합계 > 100%
- ❌ 활성 전략이 미구현 인디케이터 참조
- ❌ 하나의 전략에 상충하는 아키타입 (예: breakout 진입 + mean reversion 청산)

## Guardrails — WARNINGS (경고)

- ⚠️ `max_hold` 미설정 (무한 보유 위험)
- ⚠️ 인트라데이 `once_per_day: false` (과매매 위험)
- ⚠️ 스크리너와 청산에서 같은 인디케이터가 반대 방향
- ⚠️ 스윙에 `trailing_stop` 사용 (보통 `trailing_ma`가 적합)
- ⚠️ 스크리너 조건이 진입보다 엄격 (스크리너는 pre-filter)
- ⚠️ Risk/Reward < 1:1 (`stop_loss > take_profit`)
- ⚠️ 평균회귀 전략에 `cooldown_bars` 미설정 (whipsaw 재진입)
- ⚠️ **스크리너↔진입 조건 불일치**: 모멘텀 스크리너(거래량 급증, 등락률 상위) + 과매도 진입(RSI<30) = 모순. 스크리너가 선별하는 종목 특성과 진입 조건의 논리가 일치해야 함.

## Common Mistakes

| 실수 | 수정 |
|------|------|
| SL pct 불일치 (risk vs exit) | 양쪽 동일 값 유지 |
| 인트라데이에 eod_exit 누락 | `eod_exit` 필수 추가 |
| scoring + AND 조건 혼합 | scoring이면 `buy_conditions`만 사용 |
| 스크리너 없이 전종목 진입 | 최소 유동성 + 가격 필터 추가 |
| 미구현 인디케이터 enabled | `enabled: false` + `# 🔮` 주석 |
| **모멘텀 스크리너 + 평균회귀 진입** | 스크리너가 모멘텀(거래량 급증, 등락률 상위)으로 선별하면 진입도 모멘텀 논리 사용. 과매도(RSI<30) 진입은 평균회귀 스크리너와 조합. |

## References

- **Schema**: `references/schema-reference.md` — 전체 YAML 스키마
- **Archetypes**: `references/strategy-archetypes.md` — 16개 아키타입 템플릿
- **Compatibility**: `references/compatibility-matrix.md` — 호환성 매트릭스
