"""Live trading via JoinQuant (掘金量化) SDK."""

from loguru import logger


class LiveTrader:
    """Live trading interface (stub — requires JoinQuant token)."""

    def __init__(self, token: str | None = None):
        self.token = token
        self.connected = False
        logger.info("LiveTrader initialized (token={})", "✓" if token else "✗")

    def connect(self):
        if not self.token:
            logger.error("JoinQuant token not set — skipping connection")
            return
        # gm.set_token(self.token)
        # gm.run()
        self.connected = True
        logger.info("Connected to JoinQuant")

    def place_order(self, symbol: str, direction: str, price: float, volume: int):
        logger.info(f"ORDER: {direction} {symbol} @ {price} x {volume}")
        # gm.order(symbol=symbol, side=direction, volume=volume, price=price)
