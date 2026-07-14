# Binance Futures Testnet Trading Bot

A lightweight Python trading bot for the **Binance USDT-M Futures Testnet**.

This project was developed as part of a Python Developer application task. It provides both a command-line interface and a Streamlit web interface for placing and monitoring Futures orders on Binance Testnet.

---

## Features

- Place **Market Orders**
- Place **Limit Orders**
- Supports **BUY** and **SELL**
- Binance Futures Testnet integration
- Command Line Interface (argparse)
- Streamlit Web Interface
- Input validation
- Structured logging
- Order status checking
- Exception handling

---

## Project Structure

```text
.
├── app.py                  # Streamlit UI
├── client.py               # CLI entry point
├── orders.py               # Binance API wrapper
├── logger.py               # Logging utility
├── logs/
│   ├── ORDER/
│   └── ERROR/
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## Requirements

- Python 3.10+
- uv
- Binance Futures Testnet Account

Install uv if needed:

```bash
pip install uv
```

---

## Installation

unzip the file:

```bash 
cd filename
```

Install all dependencies:

```bash
uv sync
```

Activate the virtual environment.

Linux/macOS

```bash
source .venv/bin/activate
```

Windows

```powershell
.venv\Scripts\activate
```

---

## Binance Futures Testnet Setup

1. Visit https://testnet.binancefuture.com
2. Log in.
3. Create a Testnet API Key and Secret Key.
4. Use those credentials in either the cli by oprining client.py and copy pasting the keys there or run the Streamlit application and enter it there.

---

## Running the Command Line Interface

### Market Buy

```bash
uv run python client.py BTCUSDT BUY MARKET 0.01
```

### Market Sell

```bash
uv run python client.py BTCUSDT SELL MARKET 0.01
```

### Limit Buy

```bash
uv run python client.py BTCUSDT BUY LIMIT 0.01 --price 61000
```

### Limit Sell

```bash
uv run python client.py BTCUSDT SELL LIMIT 0.01 --price 65000
```

---

## Running the Streamlit UI

```bash
uv run streamlit run app.py
```

Enter your Binance Futures Testnet API Key and Secret Key in the sidebar, connect, and place orders.

---

## Logs

Logs are automatically generated in the `logs/` directory.

```
logs/
├── ORDER/
│   └── ORDER_<date>.log
└── ERROR/
    └── ERROR_<date>.log
```

- **ORDER logs** record submitted orders and status updates.
- **ERROR logs** record API errors, validation failures, and unexpected exceptions.

---

## Error Handling

The application handles:

- Invalid API credentials
- Invalid trading symbols
- Invalid order types
- Invalid quantities or prices
- Binance API exceptions
- Network/request exceptions

All exceptions are logged before being shown to the user.

---

## Technologies Used

- Python
- uv
- Streamlit
- python-binance
- argparse
- logging

---

## Assumptions

- A valid Binance Futures Testnet account is available.
- API keys have Futures Testnet permissions enabled.
- Orders are placed only on the Binance USDT-M Futures Testnet.

---

## Author

**Aditya Shandilya**