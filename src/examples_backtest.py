"""
A very small walk-forward backtest using the trained model.
Strategy:
- For each time t in test period:
  - train model on all data before t (or load pre-trained model)
  - predict at t, if signal long -> buy $100 worth, hold one period, close at next close
  - same for short (simulate short by negative return)
This is intentionally simple and slow; it's for demonstration only.
"""
import pandas as pd
from data import fetch_ohlcv
from features_preprocessor import prepare_features
from models import train_model
from strategy_signal import prob_to_signal
from utils_logger import info

def run_backtest():
    df = fetch_ohlcv(limit=500)
    feats = prepare_features(df)
    # use first 70% as initial train, last 30% as walk-forward test
    n = len(feats)
    split = int(n * 0.7)
    results = []
    for i in range(split, n-1):  # n-1 because we will access next period's close
        train_df = feats.iloc[:i]
        test_row = feats.iloc[i:i+1]
        # train
        model, _ = train_model(train_df)
        prob, cls = model.predict_proba(test_row.drop(columns=['target']))[0][1], int(model.predict(test_row.drop(columns=['target']))[0])
        sig = prob_to_signal(prob)
        price_now = df['close'].iloc[i]
        price_next = df['close'].iloc[i+1]
        ret = (price_next - price_now) / price_now
        pnl = 0.0
        if sig == "long":
            pnl = ret * 100.0  # $100 * return
        elif sig == "short":
            pnl = -ret * 100.0
        results.append({
            "datetime": feats.index[i],
            "signal": sig,
            "prob": prob,
            "pnl": pnl
        })
    res_df = pd.DataFrame(results).set_index('datetime')
    info(f"Backtest periods: {len(res_df)}")
    info(f"Total PnL: ${res_df['pnl'].sum():.2f}")
    info(f"Number of trades: {(res_df['signal']!='neutral').sum()}")
    print(res_df.head())
    return res_df

if __name__ == "__main__":
    run_backtest()