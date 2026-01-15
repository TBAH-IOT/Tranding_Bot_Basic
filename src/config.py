# Basic configuration
SYMBOL = "BTCUSDT"       # Binance symbol (no slash)
INTERVAL = "1h"          # Binance kline interval (e.g., 1m, 5m, 1h, 1d)
LIMIT = 1000             # number of candles to fetch (max 1000 for Binance)
LOOKBACK = 24            # lookback window used for rolling features (hours)
MODEL_PATH = "model.joblib"
RANDOM_STATE = 42