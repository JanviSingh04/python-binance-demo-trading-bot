# Binance Futures Trading Bot

A simplified trading bot built in Python for Binance Futures Demo/Testnet.

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command-line interface using Typer
- Logging support
- Error handling
- Input validation
- Binance Futures REST API integration

---

## Project Structure

```bash
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
├── cli.py
├── final_test.py
├── requirements.txt
└── README.md