Project nhỏ: 
- Lấy dữ liệu giá OHLCV từ Binance public REST API
- Tiền xử lý (SMA, returns, RSI)
- Mô hình dự đoán nhẹ: Logistic Regression (dự đoán giá tăng/giảm next candle)
- Script demo để train, predict và backtest đơn giản

Cảnh báo:
- Mã chỉ dành cho mục đích học và thử nghiệm. KHÔNG dùng trực tiếp cho giao dịch tiền thật.
- Luôn test trên dữ liệu lịch sử và paper-trade trước khi live.

Yêu cầu:
- Python 3.8+
- pip install -r requirements.txt

Files chính:
- run.py                # demo: fetch dữ liệu, train model, predict latest signal
- examples/backtest.py  # backtest rất đơn giản, walk-forward
- src/data/client.py
- src/features/preprocessor.py
- src/models/simple_model.py
- src/strategy/signal.py
- src/executor/dry_run.py
- src/config.py
- src/utils/logger.py