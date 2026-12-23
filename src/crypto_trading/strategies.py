"""Multi-factor adaptive strategies per asset class (enhanced v231 with ADX, Donchian, Parabolic SAR proxies)."""
import pandas as pd
import numpy as np
from typing import List, Dict, Any

def _sma(series: pd.Series, window: int) -> pd.Series:
    return series.rolling(window, min_periods=1).mean()

def _ema(series: pd.Series, span: int) -> pd.Series:
    return series.ewm(span=span, adjust=False).mean()

def generate_signals(df: pd.DataFrame, asset_class: str = "major") -> List[Dict[str, Any]]:
    """Generate informational signals only. No execution."""
    if df.empty or len(df) < 20:
        return []
    close = df["close"]
    high = df["high"]
    low = df["low"]
    volume = df["volume"]
    open_ = df["open"]

    # Basic indicators
    rsi = _compute_rsi(close)
    stoch_rsi = _compute_stoch_rsi(rsi)
    macd_hist = _compute_macd_hist(close)
    bb_pct = _compute_bb_pct(close)
    atr = _compute_atr(high, low, close)
    vwap_dev = _compute_vwap_dev(close, volume)
    ichimoku = _compute_ichimoku_proxy(high, low, close)
    supertrend = _compute_supertrend_proxy(high, low, close, atr)
    ha_dir = _compute_heikin_ashi_dir(open_, high, low, close)
    adx = _compute_adx_proxy(high, low, close)
    donchian = _compute_donchian_proxy(high, low, close)
    psar = _compute_psar_proxy(high, low, close)

    # Multi-horizon (extended)
    horizons = [5, 10, 20, 50, 100, 200]
    trend_scores = []
    for h in horizons:
        if len(close) >= h:
            sma = _sma(close, h)
            trend_scores.append((close.iloc[-1] - sma.iloc[-1]) / (atr.iloc[-1] + 1e-8))

    # Composite score (tanh-normalized, adaptive per asset class)
    score = 0.0
    weights = _get_weights(asset_class)
    score += weights.get("rsi", 0.06) * (50 - rsi.iloc[-1]) / 50
    score += weights.get("stoch_rsi", 0.1) * (0.5 - stoch_rsi.iloc[-1]) * 2
    score += weights.get("macd", 0.06) * np.tanh(macd_hist.iloc[-1] * 10)
    score += weights.get("bb", 0.06) * (0.5 - bb_pct.iloc[-1]) * 2
    score += weights.get("vwap", 0.06) * np.tanh(vwap_dev.iloc[-1] * 5)
    score += weights.get("ichimoku", 0.1) * ichimoku
    score += weights.get("supertrend", 0.12) * supertrend
    score += weights.get("ha_dir", 0.08) * ha_dir
    score += weights.get("adx", 0.1) * (adx - 0.25) * 2  # higher ADX boosts trend
    score += weights.get("donchian", 0.08) * donchian
    score += weights.get("psar", 0.08) * psar
    score += weights.get("trend", 0.1) * (np.mean(trend_scores) if trend_scores else 0)
    score = np.tanh(score)

    # Anomaly dampening
    if abs(stoch_rsi.iloc[-1] - 0.5) > 0.4 or abs(vwap_dev.iloc[-1]) > 0.1 or abs(supertrend) < 0.1 or adx < 0.15:
        score *= 0.7

    signal = "hold"
    if score > 0.3:
        signal = "buy"
    elif score < -0.3:
        signal = "sell"

    return [{
        "timestamp": str(df["timestamp"].iloc[-1]) if "timestamp" in df.columns else "n/a",
        "asset_class": asset_class,
        "signal": signal,
        "score": round(float(score), 4),
        "rsi": round(float(rsi.iloc[-1]), 2),
        "stoch_rsi": round(float(stoch_rsi.iloc[-1]), 3),
        "supertrend": round(float(supertrend), 3),
        "ha_dir": round(float(ha_dir), 3),
        "adx": round(float(adx), 3),
        "donchian": round(float(donchian), 3),
        "psar": round(float(psar), 3),
        "version": "231-enhanced"
    }]

def _compute_rsi(close: pd.Series, period: int = 14) -> pd.Series:
    delta = close.diff()
    gain = delta.where(delta > 0, 0).rolling(period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(period).mean()
    rs = gain / (loss + 1e-8)
    return 100 - (100 / (1 + rs))

def _compute_stoch_rsi(rsi: pd.Series, period: int = 14) -> pd.Series:
    min_rsi = rsi.rolling(period).min()
    max_rsi = rsi.rolling(period).max()
    return (rsi - min_rsi) / (max_rsi - min_rsi + 1e-8)

def _compute_macd_hist(close: pd.Series) -> pd.Series:
    ema12 = _ema(close, 12)
    ema26 = _ema(close, 26)
    macd = ema12 - ema26
    signal = _ema(macd, 9)
    return macd - signal

def _compute_bb_pct(close: pd.Series, window: int = 20) -> pd.Series:
    mid = _sma(close, window)
    std = close.rolling(window).std()
    upper = mid + 2 * std
    lower = mid - 2 * std
    return (close - lower) / (upper - lower + 1e-8)

def _compute_atr(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> pd.Series:
    tr = pd.concat([high - low, (high - close.shift()).abs(), (low - close.shift()).abs()], axis=1).max(axis=1)
    return tr.rolling(period).mean()

def _compute_vwap_dev(close: pd.Series, volume: pd.Series, window: int = 20) -> pd.Series:
    typical = close  # simplified
    vwap = (typical * volume).rolling(window).sum() / (volume.rolling(window).sum() + 1e-8)
    return (close - vwap) / (vwap + 1e-8)

def _compute_ichimoku_proxy(high: pd.Series, low: pd.Series, close: pd.Series) -> float:
    """Simplified Ichimoku cloud proxy: positive if price above cloud proxy."""
    tenkan = (high.rolling(9).max() + low.rolling(9).min()) / 2
    kijun = (high.rolling(26).max() + low.rolling(26).min()) / 2
    span_a = (tenkan + kijun) / 2
    span_b = (high.rolling(52).max() + low.rolling(52).min()) / 2
    cloud_top = pd.concat([span_a, span_b], axis=1).max(axis=1).iloc[-1]
    cloud_bot = pd.concat([span_a, span_b], axis=1).min(axis=1).iloc[-1]
    price = close.iloc[-1]
    if price > cloud_top:
        return 1.0
    if price < cloud_bot:
        return -1.0
    return 0.0

def _compute_supertrend_proxy(high: pd.Series, low: pd.Series, close: pd.Series, atr: pd.Series, multiplier: float = 3.0) -> float:
    """Simplified Supertrend proxy: 1 if close > upper band proxy, -1 otherwise."""
    hl2 = (high + low) / 2
    upper = hl2 + multiplier * atr
    lower = hl2 - multiplier * atr
    if close.iloc[-1] > upper.iloc[-1]:
        return 1.0
    if close.iloc[-1] < lower.iloc[-1]:
        return -1.0
    return 0.0

def _compute_heikin_ashi_dir(open_: pd.Series, high: pd.Series, low: pd.Series, close: pd.Series) -> float:
    """Heikin-Ashi direction proxy: 1 if HA close > HA open (bullish), else -1."""
    ha_close = (open_ + high + low + close) / 4
    ha_open = (open_.shift(1) + close.shift(1)) / 2
    ha_open.iloc[0] = open_.iloc[0]
    if ha_close.iloc[-1] > ha_open.iloc[-1]:
        return 1.0
    return -1.0

def _compute_adx_proxy(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> float:
    """Simplified ADX proxy (0-1 scale) based on directional movement strength."""
    plus_dm = high.diff().where(high.diff() > low.diff().abs(), 0).clip(lower=0)
    minus_dm = low.diff().abs().where(low.diff().abs() > high.diff(), 0).clip(lower=0)
    tr = pd.concat([high - low, (high - close.shift()).abs(), (low - close.shift()).abs()], axis=1).max(axis=1)
    atr = tr.rolling(period).mean()
    plus_di = 100 * (plus_dm.rolling(period).mean() / (atr + 1e-8))
    minus_di = 100 * (minus_dm.rolling(period).mean() / (atr + 1e-8))
    dx = 100 * (plus_di - minus_di).abs() / (plus_di + minus_di + 1e-8)
    adx = dx.rolling(period).mean().iloc[-1] / 100.0  # normalize to 0-1
    return float(np.clip(adx, 0, 1))

def _compute_donchian_proxy(high: pd.Series, low: pd.Series, close: pd.Series, window: int = 20) -> float:
    """Donchian Channels breakout proxy: 1 above upper, -1 below lower, 0 inside."""
    upper = high.rolling(window).max().iloc[-1]
    lower = low.rolling(window).min().iloc[-1]
    price = close.iloc[-1]
    if price > upper:
        return 1.0
    if price < lower:
        return -1.0
    return 0.0

def _compute_psar_proxy(high: pd.Series, low: pd.Series, close: pd.Series) -> float:
    """Simplified Parabolic SAR proxy: 1 if close > recent extreme (bullish), -1 otherwise."""
    # Very simplified: based on recent high/low acceleration
    recent_high = high.rolling(10).max().iloc[-1]
    recent_low = low.rolling(10).min().iloc[-1]
    price = close.iloc[-1]
    if price > (recent_high + recent_low) / 2:
        return 1.0
    return -1.0

def _get_weights(asset_class: str) -> Dict[str, float]:
    base = {"rsi": 0.06, "stoch_rsi": 0.1, "macd": 0.06, "bb": 0.06, "vwap": 0.06, "ichimoku": 0.1, "supertrend": 0.12, "ha_dir": 0.08, "adx": 0.1, "donchian": 0.08, "psar": 0.08, "trend": 0.1}
    if asset_class in ("high_vol", "meme", "ai"):
        base["stoch_rsi"] = 0.18
        base["ha_dir"] = 0.12
        base["psar"] = 0.12
        base["trend"] = 0.08
    elif asset_class == "stable":
        base["bb"] = 0.2
        base["donchian"] = 0.15
        base["trend"] = 0.04
    elif asset_class in ("major", "perp", "layer1", "layer2"):
        base["supertrend"] = 0.15
        base["ichimoku"] = 0.12
        base["adx"] = 0.15
        base["trend"] = 0.15
    return base
