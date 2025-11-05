from .base import AlphaBase
from typing import Dict, Any, Optional


class AlphaMultiAsset(AlphaBase):
    name = "alpha_4_multi_asset"

    def __init__(self, threshold: float = 0.01) -> None:
        self.threshold = threshold
        self.prev_close: Dict[str, float] = {}

    def on_bar(self, symbol: str, timeframe: str, bar: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        close = bar.get("close", 0.0)
        prev = self.prev_close.get(symbol, close)
        ret = (close - prev) / prev if prev else 0.0
        self.prev_close[symbol] = close
        if ret > self.threshold:
            return {"direction": "LONG", "strength": ret, "size": 1}
        if ret < -self.threshold:
            return {"direction": "SHORT", "strength": -ret, "size": 1}
        return None