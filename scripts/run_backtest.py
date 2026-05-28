#!/usr/bin/env python3
"""Run a backtest for a given strategy."""

import sys
import argparse
sys.path.insert(0, ".")

from data.fetcher import load_data
from strategies.ma_cross import MACrossStrategy
from backtest.runner import run_backtest, print_results

STRATEGIES = {
    "ma_cross": MACrossStrategy,
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--strategy", default="ma_cross", choices=STRATEGIES.keys())
    parser.add_argument("--stock", default="000001")
    parser.add_argument("--cash", type=float, default=100_000)
    args = parser.parse_args()

    data = load_data(args.stock)
    if data.empty:
        print(f"No data for {args.stock}, run fetch_data.py first")
        sys.exit(1)

    cerebro = run_backtest(
        data=data,
        strategy_cls=STRATEGIES[args.strategy],
        initial_cash=args.cash,
    )
    print_results(cerebro)
    cerebro.plot()
