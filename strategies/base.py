"""Base strategy interface."""

from abc import ABC, abstractmethod
import backtrader as bt


class BaseStrategy(ABC):
    """Abstract base for all trading strategies."""

    @abstractmethod
    def get_backtrader_strategy(self) -> type[bt.Strategy]:
        """Return the backtrader Strategy class for backtesting."""
        ...

    @abstractmethod
    def params(self) -> dict:
        """Return default parameters."""
        ...
