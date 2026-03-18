# Binance Futures Testnet Trading Bot

## Setup

1. Install dependencies:
pip install -r requirements.txt

2. Get API keys from Binance Futures Testnet

## Run Examples

### MARKET Order
python cli.py --api_key YOUR_KEY --api_secret YOUR_SECRET --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### LIMIT Order
python cli.py --api_key YOUR_KEY --api_secret YOUR_SECRET --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000

## Features
- Market & Limit orders
- CLI input
- Logging
- Error handling

## Logs
Check trading_bot.log for logs