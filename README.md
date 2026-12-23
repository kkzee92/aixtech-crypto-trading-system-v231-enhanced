# AIxTech Crypto Trading System v231-Enhanced

> Enhanced paper-only automated cryptocurrency trading information system with advanced multi-factor adaptive strategies per asset class, refined indicators (ADX proxy for trend strength, Donchian Channels breakout proxy, Parabolic SAR proxy, enhanced Supertrend/Heikin-Ashi, multi-horizon 5/10/20/50/100/200 with adaptive regime weighting and volume-price confluence), improved regime detection via ADX and volatility clustering, advanced anomaly detection, and strengthened zero-trust cyber/data security architecture. Research and educational purposes only. Builds on v228/v230 and modular patterns from zeekiankok92.

**Disclaimer:** No live order execution, no withdrawal permissions, no financial advice. Cryptocurrency trading involves substantial risk of loss. This is a paper-only information and signal system.

## Overview
Further enhancements over prior versions:

- Added ADX proxy for quantifying trend strength and regime filtering
- Added Donchian Channels (upper/lower) breakout proxy for range and trend confirmation
- Added Parabolic SAR proxy for trailing stop and reversal signals
- Enhanced multi-horizon trend confluence with ADX-weighted adaptive scoring
- Improved regime detection combining ADX thresholds, volatility clustering, and volume
- Improved anomaly detection incorporating ADX extremes, Donchian breaks, and SAR reversals
- Strengthened zero-trust security: further expanded secret redaction (more AI-agent frameworks, RWA platforms, restaking protocols, modular DA, newer L2/L3, Grok/xAI variants, abstract/solana-svm, trading-bot SDKs, yield/perp DEXes, chain-specific keys, Hyperliquid, Story, EigenLayer, Celestia), tighter volume entropy, continuity, gap, spike, and ADX-consistency checks; improved audit log integrity with sequence and type checks
- Synthetic data mode by default for CI and safe development
- Modular structure for extensibility, inspired by zeekiankok92 AI harness patterns

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m crypto_trading demo
PYTHONPATH=src python -m crypto_trading demo --asset-class defi
PYTHONPATH=src python -m crypto_trading demo --asset-class perp
PYTHONPATH=src python -m crypto_trading demo --asset-class layer2
PYTHONPATH=src python -m crypto_trading demo --asset-class meme
PYTHONPATH=src python -m crypto_trading demo --asset-class high_vol
PYTHONPATH=src python -m crypto_trading demo --asset-class ai
```

## Architecture
See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Strategies
See [docs/trading-strategies.md](docs/trading-strategies.md).

## Security
See [SECURITY.md](SECURITY.md).

## Licence
MIT
