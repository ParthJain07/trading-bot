# Binance Futures Testnet Trading Bot (USDT-M)

A structured, robust Python CLI trading application built to place Market and Limit orders on the Binance Futures Testnet (USDT-M). It features a clean modular architecture, rigorous input validation, exception handling, and structured logging.

---

## 🚀 Features
- **Supported Orders:** MARKET and LIMIT orders (USDT-M Futures).
- **Supported Sides:** BUY (Long) and SELL (Short).
- **Input Validation:** Comprehensive CLI argument validation using custom validators.
- **Error Handling:** Graceful handling of Binance API errors, network connection issues, and invalid inputs.
- **Structured Logging:** Automated logging of order requests, execution summaries, and errors to both terminal and a persistent log file (`trading_bot.log`).

---

## 📁 Project Structure
```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py        # Binance client wrapper & Testnet URL configuration
│   ├── logging_config.py# Logger setup (Console & File handlers)
│   ├── orders.py        # Order placement logic & error handling
│   └── validators.py    # Input validation rules
│
├── cli.py               # Command-line interface entry point
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
