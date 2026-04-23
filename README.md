# Binance Futures Testnet Trading Bot

This repository contains the codebase for the **Python Developer Application Task** for the Primetrade.ai team. It is a robust, production-ready CLI application that interacts with the Binance Futures Testnet (USDT-M).

## Features Implemented
* **Core Requirements:** Fully functional `MARKET` and `LIMIT` orders on the Futures Testnet.
* **Architecture:** Strict separation of concerns (Client Layer, Validation Layer, Execution Layer, CLI Layer).
* **Robust Logging:** A rotating file logger captures all API network requests and tracebacks cleanly in `bot.log`.
* **Bonus 1 (Extended Orders):** Implemented `STOP_MARKET` order handling logic.
* **Bonus 2 (Enhanced UX):** Powered by `Typer` and `Rich`, featuring interactive prompts, formatted output tables, and pre-execution confirmations.

---

## 🛠️ Setup Instructions

### 1. Requirements
Ensure you are using Python 3.10+.

```bash
# Optional: Create a virtual environment
python -m venv venv
source venv/bin/activate  # Or `.\venv\Scripts\activate` on Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. API Credentials
You must register on the [Binance Futures Testnet](https://testnet.binancefuture.com/) to generate API Keys. 

1. Create a `.env` file in the root directory (you can rename `.env.example`).
2. Add your keys:
    ```env
    BINANCE_API_KEY="your_testnet_key_here"
    BINANCE_API_SECRET="your_testnet_secret_here"
    ```

---

## 🚀 How to Run Examples

The bot uses an interactive CLI. You can view all options by running:
```bash
python cli.py trade --help
```

### Place a Market Order
```bash
python cli.py trade BTCUSDT --side BUY --type MARKET --qty 0.01
```

### Place a Limit Order
```bash
python cli.py trade ETHUSDT --side SELL --type LIMIT --qty 0.5 --price 3500.00
```

### Place a Stop Market Order (Bonus)
```bash
python cli.py trade BNBUSDT --side BUY --type STOP_MARKET --qty 1 --price 600.00 --stopPrice 590.00
```

---

## 📝 Assumptions & Edge Cases Handled
1. **Quantity Constraints:** The quantity must abide by the lot size rules of the specific symbol on Binance. Pydantic validates it is `> 0`.
2. **Network Timeouts:** Uses `binance.exceptions` to catch and gracefully format network failures instead of dumping raw stack traces to the user.
3. **Environment Isolation:** Relies entirely on `.env` file abstraction so secrets are never accidentally commited (see `.gitignore`).
