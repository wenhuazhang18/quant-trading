# Quant Trading System — A-Share

A Python-based quantitative trading system for China A-share market.

## Architecture

```
quant-trading/
├── config/          # Configuration
├── data/            # Data fetching & processing (akshare)
├── strategies/      # Trading strategies (backtrader)
├── backtest/        # Backtesting engine
├── trader/          # Live trading (JoinQuant SDK)
├── utils/           # Logging, notifications (Feishu)
├── scripts/         # Entry points
└── tests/           # Unit tests
```

## Setup

```bash
source ~/quant_env/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
# Fetch market data
python scripts/fetch_data.py

# Run backtest
python scripts/run_backtest.py --strategy ma_cross

# Start live trading
python scripts/run_live.py
```
