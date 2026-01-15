import pandas as pd
import numpy as np

def sma(series: pd.Series, window: int) -> pd.Series:
    return series.rolling(window=window).mean()

def returns(series: pd.Series) -> pd.Series:
    return series.pct_change()

def rsi(series: pd.Series, window: int = 14) -> pd.Series:
    # Simple RSI implementation
    delta = series.diff()
    up = delta.clip(lower=0)
    down = -1 * delta.clip(upper=0)
    ma_up = up.rolling(window=window, min_periods=window).mean()
    ma_down = down.rolling(window=window, min_periods=window).mean()
    rs = ma_up / (ma_down.replace(0, np.nan))
    rsi = 100 - (100 / (1 + rs))
    return rsi.fillna(50)  # neutral for early rows

def prepare_features(df: pd.DataFrame, lookback: int = 24) -> pd.DataFrame:
    """
    Input: raw OHLCV df indexed by datetime
    Output: features DataFrame aligned with original index (rows with NaN dropped)
    Features:
      - close returns (prev)
      - SMA short (lookback/3), SMA long (lookback)
      - RSI (14)
      - volume change (pct)
    Also produce target column 'target': 1 if next close > current close else 0
    """
    df = df.copy()
    df['close'] = df['close'].astype(float)
    df['ret_1'] = df['close'].pct_change().fillna(0)
    df['sma_short'] = sma(df['close'], max(3, lookback // 3))
    df['sma_long'] = sma(df['close'], lookback)
    df['rsi'] = rsi(df['close'], window=14)
    df['vol_chg'] = df['volume'].pct_change().fillna(0)

    # target: whether next close is higher than current
    df['target'] = (df['close'].shift(-1) > df['close']).astype(int)
    # drop last row because target is NaN for final candle
    df = df.dropna()
    features = df[['ret_1','sma_short','sma_long','rsi','vol_chg','target']].copy()
    return features