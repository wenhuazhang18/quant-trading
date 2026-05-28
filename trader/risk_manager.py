"""Risk management controls."""

from dataclasses import dataclass


@dataclass
class RiskConfig:
    max_position_pct: float = 0.20    # 单票仓位上限
    stop_loss_pct: float = 0.05       # 止损线
    max_drawdown_pct: float = 0.15    # 最大回撤
    max_positions: int = 5            # 最多持仓数


class RiskManager:
    def __init__(self, config: RiskConfig):
        self.config = config

    def check_order(self, symbol: str, price: float, cash: float) -> bool:
        """Check if an order is within risk limits."""
        max_value = cash * self.config.max_position_pct
        order_value = price  # simplified
        return order_value <= max_value

    def should_stop(self, portfolio_value: float, peak_value: float) -> bool:
        if peak_value <= 0:
            return False
        drawdown = (peak_value - portfolio_value) / peak_value
        return drawdown >= self.config.max_drawdown_pct
