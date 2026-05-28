"""Backtesting runner using backtrader."""

import backtrader as bt
import pandas as pd
from loguru import logger


def run_backtest(
    data: pd.DataFrame,
    strategy_cls: type[bt.Strategy],
    strategy_params: dict | None = None,
    initial_cash: float = 100_000,
    commission: float = 0.00025,
) -> bt.Cerebro:
    """Run a backtest and return the cerebro instance."""

    cerebro = bt.Cerebro()
    cerebro.broker.setcash(initial_cash)
    cerebro.broker.setcommission(commission=commission)

    if strategy_params:
        cerebro.addstrategy(strategy_cls, **strategy_params)
    else:
        cerebro.addstrategy(strategy_cls)

    data_feed = bt.feeds.PandasData(dataname=data)
    cerebro.adddata(data_feed)

    logger.info(f"Starting portfolio value: {cerebro.broker.getvalue():.2f}")
    results = cerebro.run()
    logger.info(f"Final portfolio value: {cerebro.broker.getvalue():.2f}")

    return cerebro


def print_results(cerebro: bt.Cerebro):
    """Print backtest results."""
    print(f"\n{'='*40}")
    print(f"Final Value:    {cerebro.broker.getvalue():.2f}")
    print(f"Return:         {(cerebro.broker.getvalue() / 100_000 - 1) * 100:.2f}%")
    print(f"{'='*40}")
