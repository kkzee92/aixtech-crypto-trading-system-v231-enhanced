# Architecture Overview - v231 Enhanced

## High-Level Design
Modular paper-only system with enhanced strategy (ADX proxy, Donchian Channels, Parabolic SAR proxy, Supertrend/Heikin-Ashi, multi-horizon confluence 5-200 with adaptive regime and volume-price weighting via ADX, improved regime detection) and security layers (per-event key rotation, expanded redaction including newer chains, AI agents, RWA, modular DA, Story Protocol, Eclipse, EigenLayer, Celestia, Grok, abstract/solana-svm, trading bots, yield/perp, stronger integrity, volume spike, continuity, gap, entropy-aware, and ADX-consistency checks, and validation).

## Security Principles
Zero-trust: no hardcoded secrets, comprehensive redaction (exchanges, wallets, AI keys, L2/L3, modular DA, hardware, wallet connect, Hyperliquid/dYdX/Starknet/Base/Scroll/Linea, restaking/MEV, RWA, Story, Eclipse, EigenLayer, Celestia, Grok, abstract, solana SVM, trading APIs, yield, perps), HMAC-Merkle audit logs with sequence integrity, rate limiting, circuit breakers, enhanced OHLC/volume validation, input sanitization.

Synthetic data default. Educational/research only. Inspired by modular AI-agent harness patterns from zeekiankok92.
