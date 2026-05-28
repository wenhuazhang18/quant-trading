"""Moving Average Crossover Strategy."""

import backtrader as bt


class MACrossStrategy(bt.Strategy):
    """Dual moving average crossover — classic trend-following."""

    params = (
        ("fast", 5),
        ("slow", 20),
        ("printlog", True),
    )

    def __init__(self):
        self.fast_ma = bt.ind.SMA(self.data.close, period=self.params.fast)
        self.slow_ma = bt.ind.SMA(self.data.close, period=self.params.slow)
        self.crossover = bt.ind.CrossOver(self.fast_ma, self.slow_ma)
        self.order = None

    def log(self, txt):
        if self.params.printlog:
            dt = self.datas[0].datetime.date(0)
            print(f"{dt} {txt}")

    def notify_order(self, order):
        if order.status in [order.Completed]:
            action = "BUY" if order.isbuy() else "SELL"
            self.log(f"{action} @ {order.executed.price:.2f}")
        self.order = None

    def next(self):
        if self.order:
            return
        if not self.position:
            if self.crossover > 0:  # 金叉
                self.order = self.buy()
                self.log(f"BUY SIGNAL (fast>{self.params.fast} crossed slow>{self.params.slow})")
        else:
            if self.crossover < 0:  # 死叉
                self.order = self.sell()
                self.log(f"SELL SIGNAL")
