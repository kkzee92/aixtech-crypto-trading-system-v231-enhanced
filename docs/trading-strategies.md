# Trading Strategies - v231 Enhanced

## Overview
Multi-factor adaptive strategies tailored per asset class. Combines trend, momentum, volatility, volume, and regime information into a scored signal (buy/sell/hold).

## Key Indicators (implemented)
- RSI, MACD histogram, Bollinger %B, Stochastic RSI, ATR, VWAP deviation, Ichimoku Cloud proxy
- Supertrend proxy, Heikin-Ashi direction proxy
- **New in v231:** ADX proxy (trend strength), Donchian Channels breakout proxy, Parabolic SAR proxy
- Multi-horizon trend (5/10/20/50/100/200) with SMA/EMA + adaptive weighting per regime/asset class + volume influence + price-volume confluence (enhanced with ADX filtering)
- Improved regime classification (trending / high_vol / ranging) using ADX thresholds, volatility clustering, and trend strength
- Anomaly detection with extremes across indicators including new ones

## Asset-Class Specific Weighting
Refined weights emphasizing:
- Higher trend + multi-horizon/Supertrend/ADX/Ichimoku for major/perp/layer
- Higher momentum + volume/Heikin-Ashi/SAR for high_vol/meme/ai
- Higher mean-reversion + volume/Donchian for stable
- Elevated volume and new factors for defi/rwa/modular

## Scoring & Signals
Composite tanh-normalized score with adaptive thresholds and anomaly dampening (now including ADX extremes, Donchian breaks, and SAR reversals).

All signals informational only. Paper-trading focused. No execution.
