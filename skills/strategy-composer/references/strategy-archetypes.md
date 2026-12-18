# Strategy Archetypes — 16개 전략 아키타입

> 4개 패밀리, 16개 아키타입. 각 전략은 **정확히 하나의 아키타입**만 따릅니다.
> ✅ = 구현 완료 | 🔮 = 미구현 (Future)

---

## Family 1: Trend Following (추세추종)

추세가 형성된 종목에 올라타서 추세가 끝날 때까지 보유하는 전략군.

---

### 1. MA Alignment — ✅ Implemented (leader)

**Family**: Trend Following
**Philosophy**: 완전 정배열(SMA20>50>200) + 거래량 확인 = 강한 상승 추세 종목 추종
**Ideal Market**: 강한 상승장, 섹터 로테이션 초기
**Key Indicators**: SMA_20, SMA_50, SMA_200, VOL_SMA_50, RSI_14, HIGHEST_HIGH_20, CHANGE_5D
**Compatible Additions**: ADX Trend Filter (추세 강도 확인), MACD (추세 모멘텀 확인)
**Incompatible With**: Mean Reversion 전체, BB Squeeze (역방향 논리)

#### YAML Template

```yaml
ma_alignment:
  name: "MA Alignment Trend"
  timeframe: "D"
  data_source: pykrx
  enabled: false  # 템플릿 — 백테스트 후 활성화

  screener:
    schedule: "07:30"
    max_results: 30
    conditions:
      - { indicator: bar_count, op: gte, value: 210 }
      # 완전 정배열 (5조건)
      - { indicator: close, op: gt, value: SMA_20 }
      - { indicator: close, op: gt, value: SMA_50 }
      - { indicator: close, op: gt, value: SMA_200 }
      - { indicator: SMA_20, op: gt, value: SMA_50 }
      - { indicator: SMA_50, op: gt, value: SMA_200 }
      # 거래량 + 유동성
      - { indicator: VOL_SMA_50, op: gte, value: 50000 }
      - { indicator: volume, op: gt, value: VOL_SMA_50 }
      # 신고가 근접 + RSI 필터
      - { indicator: close, op: gte_pct_of, value: HIGHEST_HIGH_20, pct: 95.0 }
      - { indicator: RSI_14, op: in_range, value: [35, 80] }
      # 단기 모멘텀
      - { indicator: CHANGE_5D, op: gt, value: 0 }

  signal:
    entry:
      conditions:
        # 스크리너와 동일 조건 재확인
        - { indicator: bar_count, op: gte, value: 210 }
        - { indicator: close, op: gt, value: SMA_20 }
        - { indicator: close, op: gt, value: SMA_50 }
        - { indicator: close, op: gt, value: SMA_200 }
        - { indicator: SMA_20, op: gt, value: SMA_50 }
        - { indicator: SMA_50, op: gt, value: SMA_200 }
        - { indicator: VOL_SMA_50, op: gte, value: 50000 }
        - { indicator: volume, op: gt, value: VOL_SMA_50 }
        - { indicator: close, op: gte_pct_of, value: HIGHEST_HIGH_20, pct: 95.0 }
        - { indicator: RSI_14, op: in_range, value: [35, 80] }
        - { indicator: CHANGE_5D, op: gt, value: 0 }
      order_type: limit
      risk_pct: 2.0

    exit:
      any_of:
        - type: stop_loss
          pct: 12.0
          order_type: market
          tag: sl_exit
        - type: trailing_ma
          indicator: SMA_50
          consecutive_bars: 2
          order_type: market
          tag: trail_exit
        - { indicator: close, op: lt, value: SMA_200,
            order_type: market, tag: filter_exit }
        - type: max_hold
          bars: 90
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 12.0
    trailing_ma_period: 50
    trailing_bars: 2
    risk_pct_per_trade: 2.0
    direction: "long"
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 2. MACD Crossover — 🔮 Future

**Family**: Trend Following
**Philosophy**: MACD 라인이 시그널 라인을 상향 돌파 + 히스토그램 양수 = 추세 모멘텀 확인
**Ideal Market**: 추세 전환 초기, 조정 후 재상승
**Key Indicators**: 🔮 MACD_LINE_12_26, MACD_SIGNAL_9, MACD_HIST, SMA_50, SMA_200
**Compatible Additions**: MA Alignment (추세 방향 확인), ADX (추세 강도 필터)
**Incompatible With**: Mean Reversion 전체 (추세 방향과 반대)

> **참고**: MACD는 단독 신호보다 MA 정배열과 결합할 때 가장 효과적입니다.
> 표준 파라미터: Fast=12, Slow=26, Signal=9.
> Entry: MACD_LINE crosses above MACD_SIGNAL + MACD_HIST > 0.
> Exit: MACD_LINE crosses below MACD_SIGNAL 또는 MACD_HIST 음전환.

#### YAML Template

```yaml
macd_crossover:
  name: "MACD Crossover Trend"
  timeframe: "D"
  data_source: pykrx
  enabled: false  # 🔮 requires indicator implementation

  screener:
    schedule: "07:30"
    max_results: 30
    conditions:
      - { indicator: bar_count, op: gte, value: 60 }
      # 장기 추세 확인
      - { indicator: close, op: gt, value: SMA_50 }
      - { indicator: close, op: gt, value: SMA_200 }
      # 유동성
      - { indicator: VOL_SMA_50, op: gte, value: 50000 }

  signal:
    entry:
      conditions:
        # 🔮 requires indicator implementation
        - { indicator: MACD_LINE_12_26, op: crosses_above, value: MACD_SIGNAL_9 }
        - { indicator: MACD_HIST, op: gt, value: 0 }
        # 추세 방향 확인
        - { indicator: close, op: gt, value: SMA_50 }
      order_type: limit
      risk_pct: 2.0

    exit:
      any_of:
        - type: stop_loss
          pct: 10.0
          order_type: market
          tag: sl_exit
        # 🔮 requires indicator implementation
        - { indicator: MACD_LINE_12_26, op: crosses_below, value: MACD_SIGNAL_9,
            order_type: market, tag: macd_cross_exit }
        - type: trailing_ma
          indicator: SMA_50
          consecutive_bars: 2
          order_type: market
          tag: trail_exit
        - type: max_hold
          bars: 90
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 10.0
    trailing_ma_period: 50
    trailing_bars: 2
    risk_pct_per_trade: 2.0
    direction: "long"
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 3. Ichimoku Cloud — 🔮 Future

**Family**: Trend Following
**Philosophy**: 가격이 구름 위 + 전환선>기준선 + 후행스팬 확인 = 다중 시간축 추세 확인
**Ideal Market**: 강한 추세장, 장기 보유
**Key Indicators**: 🔮 ICHI_TENKAN_9, ICHI_KIJUN_26, ICHI_SENKOU_A, ICHI_SENKOU_B, ICHI_CHIKOU
**Compatible Additions**: MA Alignment (추가 추세 확인), MACD (모멘텀 확인)
**Incompatible With**: Mean Reversion 전체, Intraday 전체 (일목균형표는 일봉 이상 적합)

#### YAML Template

```yaml
ichimoku_cloud:
  name: "Ichimoku Cloud Trend"
  timeframe: "D"
  data_source: pykrx
  enabled: false  # 🔮 requires indicator implementation

  screener:
    schedule: "07:30"
    max_results: 30
    conditions:
      - { indicator: bar_count, op: gte, value: 120 }
      # 🔮 requires indicator implementation
      # 가격이 구름 위 (선행스팬 A, B 모두 위)
      - { indicator: close, op: gt, value: ICHI_SENKOU_A }
      - { indicator: close, op: gt, value: ICHI_SENKOU_B }
      # 유동성
      - { indicator: VOL_SMA_50, op: gte, value: 50000 }

  signal:
    entry:
      conditions:
        # 🔮 requires indicator implementation
        # TK 크로스 (전환선 > 기준선)
        - { indicator: ICHI_TENKAN_9, op: crosses_above, value: ICHI_KIJUN_26 }
        # 가격이 구름 위
        - { indicator: close, op: gt, value: ICHI_SENKOU_A }
        - { indicator: close, op: gt, value: ICHI_SENKOU_B }
      order_type: limit
      risk_pct: 2.0

    exit:
      any_of:
        - type: stop_loss
          pct: 12.0
          order_type: market
          tag: sl_exit
        # 🔮 requires indicator implementation
        # 가격이 기준선 아래로 이탈
        - { indicator: close, op: crosses_below, value: ICHI_KIJUN_26,
            order_type: market, tag: kijun_exit }
        - type: max_hold
          bars: 120
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 12.0
    risk_pct_per_trade: 2.0
    direction: "long"
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 4. ADX Trend Filter — 🔮 Future

**Family**: Trend Following
**Philosophy**: ADX > 25 = 강한 추세 존재 + DI+>DI- = 상승 방향 확인
**Ideal Market**: 추세 강도가 높은 구간 (ADX 상승 중)
**Key Indicators**: 🔮 ADX_14, DI_PLUS_14, DI_MINUS_14, SMA_50
**Compatible Additions**: MA Alignment (방향 확인), MACD (모멘텀 확인)
**Incompatible With**: Mean Reversion 전체 (ADX 높을 때 평균회귀 실패)

> **주의**: ADX는 추세 **강도**이지 **방향**이 아닙니다. 반드시 DI+/DI- 또는 MA로 방향을 확인해야 합니다.
> ❌ ADX 단독 진입 금지 — 항상 방향 필터와 결합.

#### YAML Template

```yaml
adx_trend:
  name: "ADX Trend Filter"
  timeframe: "D"
  data_source: pykrx
  enabled: false  # 🔮 requires indicator implementation

  screener:
    schedule: "07:30"
    max_results: 30
    conditions:
      - { indicator: bar_count, op: gte, value: 60 }
      # 🔮 requires indicator implementation
      - { indicator: ADX_14, op: gte, value: 25 }
      - { indicator: DI_PLUS_14, op: gt, value: DI_MINUS_14 }
      # 추세 방향 확인
      - { indicator: close, op: gt, value: SMA_50 }
      # 유동성
      - { indicator: VOL_SMA_50, op: gte, value: 50000 }

  signal:
    entry:
      conditions:
        # 🔮 requires indicator implementation
        - { indicator: ADX_14, op: gte, value: 25 }
        - { indicator: DI_PLUS_14, op: gt, value: DI_MINUS_14 }
        - { indicator: close, op: gt, value: SMA_50 }
        # 거래량 서지
        - { indicator: volume, op: gte_mult, value: VOL_SMA_50, mult: 1.2 }
      order_type: limit
      risk_pct: 2.0

    exit:
      any_of:
        - type: stop_loss
          pct: 10.0
          order_type: market
          tag: sl_exit
        # 🔮 requires indicator implementation
        # ADX 하락 + DI 역전
        - { indicator: DI_PLUS_14, op: crosses_below, value: DI_MINUS_14,
            order_type: market, tag: di_cross_exit }
        - type: trailing_ma
          indicator: SMA_50
          consecutive_bars: 2
          order_type: market
          tag: trail_exit
        - type: max_hold
          bars: 90
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 10.0
    trailing_ma_period: 50
    trailing_bars: 2
    risk_pct_per_trade: 2.0
    direction: "long"
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 5. Parabolic SAR — 🔮 Future

**Family**: Trend Following
**Philosophy**: PSAR이 가격 아래 = 상승 추세, PSAR 자체가 트레일링 스탑 역할
**Ideal Market**: 강한 단방향 추세, 변동성 확대 구간
**Key Indicators**: 🔮 PSAR, SMA_50, ATR_14
**Compatible Additions**: ADX (추세 강도 확인), MA Alignment (방향 확인)
**Incompatible With**: Mean Reversion 전체, 횡보장 (PSAR whipsaw 다발)

#### YAML Template

```yaml
parabolic_sar:
  name: "Parabolic SAR Trend"
  timeframe: "D"
  data_source: pykrx
  enabled: false  # 🔮 requires indicator implementation

  screener:
    schedule: "07:30"
    max_results: 30
    conditions:
      - { indicator: bar_count, op: gte, value: 60 }
      # 🔮 requires indicator implementation
      - { indicator: close, op: gt, value: PSAR }
      - { indicator: close, op: gt, value: SMA_50 }
      - { indicator: VOL_SMA_50, op: gte, value: 50000 }

  signal:
    entry:
      conditions:
        # 🔮 requires indicator implementation
        # PSAR 반전 (아래로 전환 = 상승 시작)
        - { indicator: close, op: crosses_above, value: PSAR }
        - { indicator: close, op: gt, value: SMA_50 }
      order_type: limit
      risk_pct: 2.0

    exit:
      any_of:
        - type: stop_loss
          pct: 10.0
          order_type: market
          tag: sl_exit
        # 🔮 requires indicator implementation
        # PSAR 반전 (위로 전환 = 하락 시작)
        - { indicator: close, op: crosses_below, value: PSAR,
            order_type: market, tag: psar_exit }
        - type: max_hold
          bars: 60
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 10.0
    risk_pct_per_trade: 2.0
    direction: "long"
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

## Family 2: Breakout (돌파)

가격이 주요 저항선을 돌파할 때 진입하여 모멘텀을 추종하는 전략군.

---

### 6. New High Breakout — ✅ Implemented (oneil)

**Family**: Breakout
**Philosophy**: SMA50/200 위 + 50일 신고가 돌파 + 거래량 1.2배 서지 = CAN SLIM 브레이크아웃
**Ideal Market**: 대형 우량주 상승장, 실적 시즌
**Key Indicators**: SMA_50, SMA_200, HIGHEST_HIGH_50_PREV, VOL_SMA_50, RSI_14
**Compatible Additions**: ADX (추세 강도), MACD (모멘텀 확인)
**Incompatible With**: Mean Reversion 전체 (신고가 돌파 ↔ 평균 회귀 = 정반대)

#### YAML Template

```yaml
new_high_breakout:
  name: "New High Breakout (O'Neil)"
  timeframe: "D"
  data_source: pykrx
  enabled: false  # 템플릿 — 백테스트 후 활성화

  screener:
    schedule: "07:30"
    max_results: 30
    include_only_top: 100  # 시총 상위 100개 대형주
    conditions:
      - { indicator: close, op: gt, value: SMA_50 }
      - { indicator: close, op: gt, value: SMA_200 }
      - { indicator: close, op: gt, value: HIGHEST_HIGH_50_PREV }
      - { indicator: volume, op: gte_mult, value: VOL_SMA_50, mult: 1.2 }
      - { indicator: close, op: gte, value: 5000 }
      - { indicator: VOL_SMA_50, op: gte, value: 50000 }
      - { indicator: RSI_14, op: lte, value: 80 }

  signal:
    entry:
      conditions:
        - { indicator: close, op: gt, value: SMA_50 }
        - { indicator: close, op: gt, value: SMA_200 }
        - { indicator: close, op: gt, value: HIGHEST_HIGH_50_PREV }
        - { indicator: volume, op: gte_mult, value: VOL_SMA_50, mult: 1.2 }
      order_type: limit
      risk_pct: 2.0

    exit:
      any_of:
        - type: stop_loss
          pct: 8.0
          order_type: market
          tag: sl_exit
        - { indicator: close, op: crosses_below, value: SMA_50,
            order_type: market, tag: sma50_exit }
        - type: max_hold
          bars: 60
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 8.0
    risk_pct_per_trade: 2.0
    direction: "long"
    price_buffer_pct: 0.1
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 7. Donchian Channel (Turtle) — 🔮 Future

**Family**: Breakout
**Philosophy**: 20일 채널 상단 돌파 진입, 10일 채널 하단 이탈 청산 (터틀 트레이딩)
**Ideal Market**: 추세 시작 구간, 변동성 확대기
**Key Indicators**: 🔮 DONCHIAN_HIGH_20, DONCHIAN_LOW_10, ATR_14
**Compatible Additions**: ADX (추세 강도 필터), MA Alignment (방향 확인)
**Incompatible With**: Mean Reversion 전체, BB Squeeze (다른 돌파 논리)

#### YAML Template

```yaml
donchian_turtle:
  name: "Donchian Channel (Turtle)"
  timeframe: "D"
  data_source: pykrx
  enabled: false  # 🔮 requires indicator implementation

  screener:
    schedule: "07:30"
    max_results: 30
    conditions:
      - { indicator: bar_count, op: gte, value: 60 }
      # 🔮 requires indicator implementation
      # 20일 채널 상단 근접 (5% 이내)
      - { indicator: close, op: gte_pct_of, value: DONCHIAN_HIGH_20, pct: 95.0 }
      - { indicator: VOL_SMA_50, op: gte, value: 50000 }

  signal:
    entry:
      conditions:
        # 🔮 requires indicator implementation
        # 20일 채널 상단 돌파
        - { indicator: close, op: gt, value: DONCHIAN_HIGH_20 }
        # 거래량 확인
        - { indicator: volume, op: gte_mult, value: VOL_SMA_50, mult: 1.0 }
      order_type: limit
      risk_pct: 2.0

    exit:
      any_of:
        - type: stop_loss
          pct: 8.0
          order_type: market
          tag: sl_exit
        # 🔮 requires indicator implementation
        # 10일 채널 하단 이탈
        - { indicator: close, op: crosses_below, value: DONCHIAN_LOW_10,
            order_type: market, tag: donchian_exit }
        - type: max_hold
          bars: 60
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 8.0
    risk_pct_per_trade: 2.0
    direction: "long"
    price_buffer_pct: 0.1
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 8. BB Squeeze Breakout — 🔮 Future

**Family**: Breakout
**Philosophy**: BB 폭 수축(squeeze) → 확장 = 변동성 폭발 돌파
**Ideal Market**: 횡보 후 돌파, 실적 발표 전후
**Key Indicators**: BB_UPPER_20_2, BB_LOWER_20_2, ATR_14, SMA_50
**Compatible Additions**: ADX (추세 강도 확인), 거래량 서지
**Incompatible With**: Mean Reversion (BB 확장 = 추세 시작, 회귀 아님)

> BB Squeeze는 BB 폭(BB_UPPER - BB_LOWER)이 N기간 최저 수준일 때 감지합니다.
> 현재 BB 폭 인디케이터가 없으므로 ATR 기반 변동성 수축으로 대체 가능합니다.

#### YAML Template

```yaml
bb_squeeze_breakout:
  name: "BB Squeeze Breakout"
  timeframe: "D"
  data_source: pykrx
  enabled: false  # 🔮 BB 폭 인디케이터 구현 필요

  screener:
    schedule: "07:30"
    max_results: 30
    conditions:
      - { indicator: bar_count, op: gte, value: 60 }
      # 변동성 수축 감지 (ATR 기반 대체)
      - { indicator: ATR_14_PCT, op: lte, value: 2.0 }
      - { indicator: close, op: gt, value: SMA_50 }
      - { indicator: VOL_SMA_50, op: gte, value: 50000 }

  signal:
    entry:
      conditions:
        # BB 상단 돌파 + 거래량 서지
        - { indicator: close, op: gt, value: BB_UPPER_20_2 }
        - { indicator: volume, op: gte_mult, value: VOL_SMA_50, mult: 1.5 }
        - { indicator: close, op: gt, value: SMA_50 }
      order_type: limit
      risk_pct: 2.0

    exit:
      any_of:
        - type: stop_loss
          pct: 8.0
          order_type: market
          tag: sl_exit
        - type: trailing_ma
          indicator: SMA_50
          consecutive_bars: 2
          order_type: market
          tag: trail_exit
        - type: max_hold
          bars: 60
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 8.0
    trailing_ma_period: 50
    trailing_bars: 2
    risk_pct_per_trade: 2.0
    direction: "long"
    price_buffer_pct: 0.1
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

## Family 3: Mean Reversion (평균회귀)

과매도/과매수 상태에서 평균으로 회귀하는 움직임을 포착하는 전략군.

---

### 9. VWAP Band Reversion — ✅ Implemented (vwap_reversal)

**Family**: Mean Reversion
**Philosophy**: VWAP 하단 밴드(-2σ) 터치 + RSI 과매도 + 캔들 패턴 = 반전 매수 (scoring)
**Ideal Market**: 상승 추세 내 일시적 과매도, 중소형주
**Key Indicators**: VWAP_LOWER_2, VWAP_LOWER_3, VWAP_UPPER_2, RSI_14, BB_LOWER_20_2, VOL_RATIO_20
**Compatible Additions**: candle_pattern (확인 필터), BB Mean Reversion (추가 과매도 확인)
**Incompatible With**: Trend Following 진입 (추세 추종 ↔ 역추세 진입 = 충돌)

#### YAML Template

```yaml
vwap_band_reversion:
  name: "VWAP Band Reversal"
  timeframe: "D"
  data_source: pykrx
  enabled: false  # 템플릿 — 백테스트 후 활성화

  indicators:
    vwap:
      source: hlc3
      anchor_type: rolling
      rolling_period: 20
    vwap_bands:
      std_dev_1: 2.0
      std_dev_2: 3.0

  screener:
    schedule: "07:30"
    data_source: pykrx
    max_results: 30
    exclude_top_market_cap: 100
    conditions:
      - { indicator: VOL_SMA_50, op: gte, value: 50000 }
      - { indicator: bar_count, op: gte, value: 60 }
      - { indicator: ATR_14_PCT, op: gte, value: 1.5 }
      - { indicator: SMA_50, op: gt, value: SMA_200 }
      - { indicator: CHANGE_20D, op: gt, value: -15 }

  signal:
    entry:
      type: scoring
      threshold: 4
      once_per_day: false
      cooldown_bars: 5
      buy_conditions:
        - { indicator: low, op: lte, value: VWAP_LOWER_2, score: 2 }
        - { indicator: low, op: lte, value: VWAP_LOWER_3, score: 1 }
        - { indicator: RSI_14, op: lte, value: 35, score: 1 }
        - { indicator: low, op: lte, value: BB_LOWER_20_2, score: 1 }
        - { indicator: VOL_RATIO_20, op: gte, value: 1.5, score: 1 }
        - { type: candle_pattern, pattern: any_bullish, score: 1 }
      sell_conditions: []
      order_type: limit
      risk_pct: 1.0

    exit:
      any_of:
        - type: stop_loss
          pct: 7.0
          order_type: market
          tag: sl_exit
        - type: take_profit
          pct: 5.0
          order_type: limit
          tag: tp_exit
        - { indicator: high, op: gte, value: VWAP_UPPER_2,
            order_type: limit, tag: vwap_upper_exit }
        - type: trailing_ma
          indicator: SMA_20
          consecutive_bars: 3
          tag: trailing_ma_exit
        - type: max_hold
          bars: 20
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 7.0
    trailing_ma_period: 20
    trailing_bars: 3
    risk_pct_per_trade: 1.0
    direction: "long"
    price_buffer_pct: 0.1
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 10. BB Mean Reversion / Momentum Goldilocks — ✅ Implemented (dbb_vp)

**Family**: Intraday (Momentum Goldilocks variant)
**Philosophy**: RSI 40-70 (Goldilocks zone) + VWAP 확인 = 적정 모멘텀 구간에서 진입
**Ideal Market**: 변동성 높은 인트라데이, 모멘텀 종목의 적정 구간
**Key Indicators**: RSI_14, VWAP, BB_LOWER_20_2, BB_UPPER_20_2
**Compatible Additions**: VWAP (가격 기준선), candle_pattern (반전 확인)
**Incompatible With**: Breakout (BB 상단 돌파 = 정반대 논리)

> **⚠️ 재설계 이력**: 기존 BB(20,2) 하단 + RSI<30 과매도 진입에서 RSI 40-70 + VWAP 확인으로 변경.
> 사유: 모멘텀 스크리너(거래량 급증 + 등락률 상위)로 선별된 종목에 과매도 진입은 모순 (anti-pattern).
> 모멘텀 스크리너 → 모멘텀 진입 논리로 일관성 확보.

#### YAML Template

```yaml
momentum_goldilocks:
  name: "Momentum Goldilocks (dbb_vp)"
  timeframe: "5"
  data_source: kis_websocket
  enabled: false  # 템플릿 — 백테스트 후 활성화

  indicators:
    bb1: { period: 20, stdev: 2.0, source: close }
    rsi: { period: 14 }
    vwap: { source: hlc3 }

  screener:
    schedule: "09:11"
    data_source: kis_ranking
    max_results: 30
    conditions:
      - { indicator: change_rate, op: gte, value: 3.0 }
      - { indicator: traded_value, op: gte, value: 300000000 }
      - { indicator: vol_increase_rate, op: gte, value: 30.0 }

  signal:
    entry:
      time_start: "09:11"
      time_end: "15:10"
      once_per_day: true
      conditions:
        # Goldilocks RSI: 과매도도 과매수도 아닌 적정 모멘텀 구간
        - { indicator: RSI_14, op: in_range, value: [40, 70] }
        # VWAP 위에서 진입 (모멘텀 확인)
        - { indicator: close, op: gte, value: VWAP }
      order_type: limit
      risk_pct: 1.0

    exit:
      any_of:
        - type: stop_loss
          pct: 2.5
          order_type: market
          tag: sl_exit
        - { indicator: high, op: gte, value: BB_UPPER_20_2,
            order_type: limit, tag: bb_upper_exit }
        - type: eod_exit
          time: "15:10"
          order_type: market
          tag: eod_exit

  risk:
    stop_loss_pct: 2.5
    eod_exit_time: "15:10"
    risk_pct_per_trade: 1.0
    once_per_day: true
    direction: "long"
    price_buffer_pct: 0.1
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 11. RSI Divergence — 🔮 Future

**Family**: Mean Reversion
**Philosophy**: 가격 신저가 + RSI 고저가 = 강세 다이버전스 (하락 모멘텀 약화)
**Ideal Market**: 하락 추세 말기, 지지선 근처
**Key Indicators**: RSI_14, LOWEST_LOW_20, SMA_50
**Compatible Additions**: BB Mean Reversion (추가 과매도 확인), candle_pattern (반전 확인)
**Incompatible With**: Trend Following 진입 (추세 방향과 반대 진입)

> 다이버전스 감지는 `disparity_divergence` 특수 타입으로 구현 가능합니다.

#### YAML Template

```yaml
rsi_divergence:
  name: "RSI Bullish Divergence"
  timeframe: "D"
  data_source: pykrx
  enabled: false  # 🔮 다이버전스 감지 로직 고도화 필요

  screener:
    schedule: "07:30"
    max_results: 30
    conditions:
      - { indicator: bar_count, op: gte, value: 60 }
      # RSI 과매도 영역
      - { indicator: RSI_14, op: lte, value: 35 }
      # 최소 유동성
      - { indicator: VOL_SMA_50, op: gte, value: 50000 }
      # 급락 종목 제외
      - { indicator: CHANGE_20D, op: gt, value: -25 }

  signal:
    entry:
      conditions:
        # 강세 다이버전스: 가격 신저가 + 이격도 상승
        - type: disparity_divergence
          direction: bullish
          sma_period: 20
        # RSI 과매도 확인
        - { indicator: RSI_14, op: lte, value: 35 }
      order_type: limit
      risk_pct: 1.0
      cooldown_bars: 10

    exit:
      any_of:
        - type: stop_loss
          pct: 7.0
          order_type: market
          tag: sl_exit
        - type: take_profit
          pct: 8.0
          order_type: limit
          tag: tp_exit
        - type: trailing_ma
          indicator: SMA_20
          consecutive_bars: 3
          tag: trailing_ma_exit
        - type: max_hold
          bars: 30
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 7.0
    take_profit_pct: 8.0
    trailing_ma_period: 20
    trailing_bars: 3
    risk_pct_per_trade: 1.0
    direction: "long"
    price_buffer_pct: 0.1
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 12. Stochastic Oscillator — 🔮 Future

**Family**: Mean Reversion
**Philosophy**: %K가 %D를 과매도 영역에서 상향 돌파 = 반전 신호
**Ideal Market**: 횡보장, 박스권 내 반등
**Key Indicators**: 🔮 STOCH_K_14_3, STOCH_D_14_3, SMA_50
**Compatible Additions**: RSI (이중 과매도 확인), BB (밴드 하단 확인)
**Incompatible With**: Trend Following 진입 (과매도 반전 ↔ 추세 추종 = 충돌)

#### YAML Template

```yaml
stochastic_reversion:
  name: "Stochastic Oscillator Reversion"
  timeframe: "D"
  data_source: pykrx
  enabled: false  # 🔮 requires indicator implementation

  screener:
    schedule: "07:30"
    max_results: 30
    conditions:
      - { indicator: bar_count, op: gte, value: 60 }
      # 🔮 requires indicator implementation
      - { indicator: STOCH_K_14_3, op: lte, value: 20 }
      - { indicator: VOL_SMA_50, op: gte, value: 50000 }

  signal:
    entry:
      conditions:
        # 🔮 requires indicator implementation
        # %K가 %D를 과매도 영역에서 상향 돌파
        - { indicator: STOCH_K_14_3, op: crosses_above, value: STOCH_D_14_3 }
        - { indicator: STOCH_K_14_3, op: lte, value: 25 }
      order_type: limit
      risk_pct: 1.0
      cooldown_bars: 5

    exit:
      any_of:
        - type: stop_loss
          pct: 6.0
          order_type: market
          tag: sl_exit
        - type: take_profit
          pct: 6.0
          order_type: limit
          tag: tp_exit
        # 🔮 requires indicator implementation
        # %K가 과매수 영역 진입
        - { indicator: STOCH_K_14_3, op: gte, value: 80,
            order_type: limit, tag: stoch_overbought_exit }
        - type: max_hold
          bars: 20
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 6.0
    take_profit_pct: 6.0
    risk_pct_per_trade: 1.0
    direction: "long"
    price_buffer_pct: 0.1
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

## Family 4: Intraday (장중)

장중 단기 가격 움직임을 포착하는 전략군. 반드시 `eod_exit` 또는 `max_hold`로 시간 경계를 설정해야 합니다.

---

### 13. Pullback Breakout — ✅ Implemented (intraday)

**Family**: Intraday
**Philosophy**: 갭업 + ORB 후 스윙고점 형성 → 눌림목 → 스윙고점 돌파 = 모멘텀 재개
**Ideal Market**: 장 초반 갭업 종목, 거래량 서지
**Key Indicators**: change_rate, vol_increase_rate, pullback_breakout (상태 머신)
**Compatible Additions**: VWAP (가격 기준선), 거래량 서지 필터
**Incompatible With**: Mean Reversion (눌림목 돌파 = 추세 재개, 회귀 아님)

#### YAML Template

```yaml
pullback_breakout:
  name: "Intraday Pullback Breakout"
  timeframe: "5"
  data_source: kis_websocket
  enabled: false  # 템플릿 — 백테스트 후 활성화

  screener:
    schedule: "09:11"
    data_source: kis_ranking
    max_results: 30
    conditions:
      - { indicator: change_rate, op: gte, value: 3.0 }
      - { indicator: change_rate, op: lte, value: 30.0 }
      - { indicator: current_price, op: gte, value: 3000 }
      - { indicator: vol_increase_rate, op: gte, value: 15.0 }

  signal:
    entry:
      time_start: "09:11"
      time_end: "15:10"
      once_per_day: true
      conditions:
        - type: pullback_breakout
          min_up_bars: 2
          min_pullback_pct: 0.3
          max_pullback_pct: 3.0
          breakout_ref: swing_high
          once_per_day: true
      order_type: limit
      risk_pct: 1.0

    exit:
      any_of:
        - type: stop_loss
          pct: 2.0
          order_type: market
          tag: sl_exit
        - type: take_profit
          pct: 5.0
          order_type: limit
          tag: tp_exit
        - type: trailing_stop
          pct: 1.5
          order_type: market
          tag: trail_exit
        - type: eod_exit
          time: "15:10"
          order_type: market
          tag: eod_exit

  risk:
    stop_loss_pct: 2.0
    take_profit_pct: 5.0
    trailing_pct: 1.5
    eod_exit_time: "15:10"
    risk_pct_per_trade: 1.0
    once_per_day: true
    direction: "long"
    price_buffer_pct: 0.1
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 14. VWAP Intraday / VWAP Bounce — ✅ Implemented (vwap_intraday)

**Family**: Intraday (VWAP Bounce variant)
**Philosophy**: close≥VWAP + low≤VWAP + RSI 35-65 = VWAP 지지 확인 후 바운스 진입
**Ideal Market**: 변동성 높은 장중, VWAP 터치 후 반등
**Key Indicators**: VWAP, RSI_14, SMA_20
**Compatible Additions**: BB (추가 지지 확인), candle_pattern (반전 확인)
**Incompatible With**: Pullback Breakout (돌파 추종 ↔ 바운스 = 다른 논리)

> **⚠️ 재설계 이력**: 기존 VWAP 하단 밴드(-2σ) + RSI<30 과매도에서 close≥VWAP + low≤VWAP + RSI 35-65로 변경.
> 사유: VWAP 터치 후 반등하는 패턴을 포착. 과매도 조건 대신 VWAP 지지 확인.
> EOD 강제 청산 없음 — 백테스트 결과 자연 청산(trailing_ma, VWAP 상단)이 우수.
> max_hold 5일은 안전망 (대부분 당일~1일 내 청산).

#### YAML Template

```yaml
vwap_bounce:
  name: "VWAP Bounce (vwap_intraday)"
  timeframe: "5"
  data_source: kis_websocket
  enabled: false  # 템플릿 — 백테스트 후 활성화

  indicators:
    vwap: { source: hlc3 }
    rsi: { period: 14 }
    sma: { periods: [20] }

  screener:
    schedule: "09:11"
    data_source: kis_ranking
    max_results: 30
    conditions:
      - { indicator: current_price, op: gte, value: 3000 }
      - { indicator: abs_change_rate, op: gte, value: 2.0 }
      - { indicator: change_rate, op: gte, value: 1.0 }

  signal:
    entry:
      time_start: "09:11"
      time_end: "15:10"
      once_per_day: false
      conditions:
        # VWAP 바운스: 종가가 VWAP 위, 저가가 VWAP 터치
        - { indicator: close, op: gte, value: VWAP }
        - { indicator: low, op: lte, value: VWAP }
        # 적정 RSI 구간 (과매도도 과매수도 아닌)
        - { indicator: RSI_14, op: in_range, value: [35, 65] }
      order_type: limit
      risk_pct: 1.0

    exit:
      any_of:
        - type: stop_loss
          pct: 2.5
          order_type: market
          tag: sl_exit
        - { indicator: high, op: gte, value: VWAP_UPPER_2,
            order_type: limit, tag: vwap_upper_exit }
        - type: trailing_ma
          indicator: SMA_20
          consecutive_bars: 2
          tag: trailing_ma_exit
        - type: max_hold
          days: 5
          order_type: market
          tag: max_hold_exit

  risk:
    stop_loss_pct: 2.5
    risk_pct_per_trade: 1.0
    direction: "long"
    price_buffer_pct: 0.1
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, trading_hours, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 15. HA Reversal — 🔮 Future (V5에서 제거됨)

**Family**: Intraday
**Philosophy**: Heikin-Ashi 캔들 색상 전환 + 확인 = 단기 반전 감지
**Ideal Market**: 변동성 높은 장중, 추세 전환 초기
**Key Indicators**: 🔮 HA_OPEN, HA_CLOSE, HA_HIGH, HA_LOW
**Compatible Additions**: 모든 아키타입의 **확인 필터**로 사용 가능 (단독 신호 ❌)
**Incompatible With**: 단독 사용 (V5 교훈: HA만으로는 false signal 과다)

> ⚠️ **V5 교훈**: HA는 V5에서 구현 후 제거되었습니다.
> 사유: "HA 필터가 유효 진입 기회를 과도하게 필터링"
> **재구현 시 주의사항**:
> - HA는 **확인 필터(confirmation filter)**로만 사용 (예: `HA_CLOSE > HA_OPEN` = 강세 HA 캔들)
> - ❌ HA 단독 진입 신호 금지 — 횡보장에서 false signal 과다
> - 다른 아키타입의 진입 조건에 추가 필터로 결합 (예: MA Alignment + HA 강세 확인)

#### YAML Template

```yaml
ha_reversal:
  name: "HA Reversal (Confirmation Filter)"
  timeframe: "5"
  data_source: kis_websocket
  enabled: false  # 🔮 requires indicator implementation
  # ⚠️ V5 교훈: HA 단독 사용 금지. 반드시 다른 아키타입과 결합.

  screener:
    schedule: "09:11"
    data_source: kis_ranking
    max_results: 30
    conditions:
      - { indicator: change_rate, op: gte, value: 2.0 }
      - { indicator: current_price, op: gte, value: 3000 }
      - { indicator: vol_increase_rate, op: gte, value: 15.0 }

  signal:
    entry:
      time_start: "09:11"
      time_end: "15:10"
      once_per_day: true
      conditions:
        # 🔮 requires indicator implementation
        # 기본 진입 조건 (다른 아키타입에서 가져옴)
        - { indicator: low, op: lte, value: BB_LOWER_20_2 }
        - { indicator: RSI_14, op: lt, value: 30 }
        # HA 확인 필터 — 강세 HA 캔들 (HA_CLOSE > HA_OPEN)
        - { indicator: HA_CLOSE, op: gt, value: HA_OPEN }
      order_type: limit
      risk_pct: 1.0

    exit:
      any_of:
        - type: stop_loss
          pct: 2.5
          order_type: market
          tag: sl_exit
        - { indicator: high, op: gte, value: BB_UPPER_20_2,
            order_type: limit, tag: bb_upper_exit }
        # 🔮 requires indicator implementation
        # HA 약세 전환 (HA_CLOSE < HA_OPEN)
        - { indicator: HA_CLOSE, op: lt, value: HA_OPEN,
            order_type: market, tag: ha_bearish_exit }
        - type: eod_exit
          time: "15:10"
          order_type: market
          tag: eod_exit

  risk:
    stop_loss_pct: 2.5
    eod_exit_time: "15:10"
    risk_pct_per_trade: 1.0
    once_per_day: true
    direction: "long"
    price_buffer_pct: 0.1
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```

---

### 16. ORB Pure — 🔮 Future

**Family**: Intraday
**Philosophy**: 순수 Opening Range Breakout — 첫 N분봉 고점/저점 돌파 진입 (눌림목 불필요)
**Ideal Market**: 장 초반 강한 방향성, 갭업/갭다운 종목
**Key Indicators**: orb (상태 머신), change_rate, vol_increase_rate
**Compatible Additions**: VWAP (가격 기준선), 거래량 서지
**Incompatible With**: Mean Reversion (ORB 돌파 = 모멘텀 추종)

> 현재 `pullback_breakout`이 ORB 후 눌림목을 요구하지만, ORB Pure는 눌림목 없이 즉시 돌파 진입.
> 더 공격적이지만 false breakout 위험이 높음.

#### YAML Template

```yaml
orb_pure:
  name: "ORB Pure Breakout"
  timeframe: "5"
  data_source: kis_websocket
  enabled: false  # 🔮 ORB 순수 돌파 로직 구현 필요

  screener:
    schedule: "09:11"
    data_source: kis_ranking
    max_results: 30
    conditions:
      - { indicator: change_rate, op: gte, value: 3.0 }
      - { indicator: change_rate, op: lte, value: 15.0 }
      - { indicator: current_price, op: gte, value: 3000 }
      - { indicator: vol_increase_rate, op: gte, value: 20.0 }

  signal:
    entry:
      time_start: "09:11"
      time_end: "11:30"  # ORB는 오전에만 유효
      once_per_day: true
      conditions:
        # ORB 캡처 후 고점 돌파
        - type: orb
          capture_minutes: 10
        # 거래량 서지 확인
        - { indicator: volume, op: gte_mult, value: VOL_SMA_50, mult: 1.5 }
      order_type: limit
      risk_pct: 1.0

    exit:
      any_of:
        - type: stop_loss
          pct: 2.0
          order_type: market
          tag: sl_exit
        - type: take_profit
          pct: 4.0
          order_type: limit
          tag: tp_exit
        - type: trailing_stop
          pct: 1.0
          order_type: market
          tag: trail_exit
        - type: eod_exit
          time: "15:10"
          order_type: market
          tag: eod_exit

  risk:
    stop_loss_pct: 2.0
    take_profit_pct: 4.0
    trailing_pct: 1.0
    eod_exit_time: "15:10"
    risk_pct_per_trade: 1.0
    once_per_day: true
    direction: "long"
    price_buffer_pct: 0.1
    disabled_gates: [daily_loss_limit, position_limit, duplicate_signal, liquidity]
    min_cnqn_rate: 70
    min_volume: 10000
    max_spread_bps: 100
```
