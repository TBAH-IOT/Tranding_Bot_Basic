import requests
import pandas as pd
from datetime import datetime
from typing import Optional
# SỬA: import theo cấu trúc "flat" - file config.py và utils_logger.py nằm cùng thư mục src
from config import SYMBOL, INTERVAL, LIMIT
from utils_logger import info, error

BINANCE_KLINES = "https://api.binance.com/api/v3/klines"

def fetch_ohlcv(symbol: Optional[str] = None, interval: Optional[str] = None, limit: Optional[int] = None) -> pd.DataFrame:
    """
    Fetch OHLCV from Binance public REST API.
    Returns DataFrame indexed by datetime with columns: open, high, low, close, volume
    """
    s = symbol or SYMBOL
    itv = interval or INTERVAL
    lim = limit or LIMIT
    params = {"symbol": s, "interval": itv, "limit": lim}
    try:
        r = requests.get(BINANCE_KLINES, params=params, timeout=10)
        r.raise_for_status()
        data = r.json()
        # kline format: [ openTime, open, high, low, close, volume, closeTime, ... ]
        rows = []
        for k in data:
            row = {
                "open_time": int(k[0]),
                "open": float(k[1]),
                "high": float(k[2]),
                "low": float(k[3]),
                "close": float(k[4]),
                "volume": float(k[5]),
                "close_time": int(k[6])
            }
            rows.append(row)
        df = pd.DataFrame(rows)
        df['datetime'] = pd.to_datetime(df['open_time'], unit='ms')
        df.set_index('datetime', inplace=True)
        df = df[['open','high','low','close','volume']]
        info(f"Fetched {len(df)} candles for {s} {itv}")
        return df
    except Exception as e:
        error(f"Failed to fetch klines: {e}")
        raise