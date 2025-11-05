from .base import AlphaBase
from typing import Dict, Any, Optional


class AlphaMTF(AlphaBase):
    name = "alpha_3_mtf"

    def __init__(self, fast: int = 10, slow: int = 50) -> None:
        self.fast = fast
        self.slow = slow
        self.closes = []

    def on_bar(self, symbol: str, timeframe: str, bar: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        self.closes.append(bar.get("close", 0.0))
        if len(self.closes) < self.slow:
            return None
        fast_ma = sum(self.closes[-self.fast:]) / self.fast
        slow_ma = sum(self.closes[-self.slow:]) / self.slow
        if fast_ma > slow_ma:
            return {"direction": "LONG", "strength": 1.0, "size": 1}
        if fast_ma < slow_ma:
            return {"direction": "SHORT", "strength": 1.0, "size": 1}
        return None