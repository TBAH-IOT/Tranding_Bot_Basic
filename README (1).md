
Quick start:
1. Tạo virtualenv, cài dependencies:
   pip install -r requirements.txt

2. Cấu hình biến môi trường (ví dụ trong `.env`):
   - BINANCE_API_KEY, BINANCE_API_SECRET
   - NEWSAPI_KEY, COVALENT_KEY, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

3. Backtest:
   python examples/run_backtest.py

4. Paper trade (testnet):
   python examples/run_paper.py

5. Run live bot (dry-run by default):
   python run_bot.py

Structure & what's inside: xem thư mục `src/`.
