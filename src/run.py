"""
Demo script:
- fetch data
- prepare features
- train model (or load existing)
- predict latest probability and signal
- print results
"""
from data import fetch_ohlcv
from features_preprocessor import prepare_features
from models import train_model, load_model, predict_latest
from strategy_signal import prob_to_signal
from executor_dry_run import execute_dry
from config import SYMBOL
from utils_logger import info

def main():
    df = fetch_ohlcv()
    feats = prepare_features(df)
    model = load_model()
    if model is None:
        info("No saved model found. Training new model...")
        model, acc = train_model(feats)
    prob, cls = predict_latest(model, feats)
    sig = prob_to_signal(prob)
    last_price = float(df['close'].iloc[-1])
    info(f"Latest close={last_price:.2f}")
    info(f"Predicted prob_up={prob:.4f}, class={cls}, signal={sig}")
    # Example sizing: fixed $100 per trade -> size = 100 / price
    usd_risk = 100.0
    size = usd_risk / last_price
    if sig in ("long", "short"):
        order = execute_dry(SYMBOL, "buy" if sig == "long" else "sell", size, price=last_price)
        info(f"Order (dry): {order}")
    else:
        info("No trade (neutral)")

if __name__ == "__main__":
    main()