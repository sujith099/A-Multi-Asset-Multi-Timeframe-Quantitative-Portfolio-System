from .base import AlphaBase
from typing import Dict, Any, Optional


class AlphaPairs(AlphaBase):
    name = "alpha_1_pairs"

    def __init__(self, spread_threshold: float = 2.0) -> None:
        self.spread_threshold = spread_threshold

    def on_bar(self, symbol: str, timeframe: str, bar: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        z = bar.get("zscore", 0.0)
        if z > self.spread_threshold:
            return {"direction": "SHORT", "strength": z, "size": 1}
        elif z < -self.spread_threshold:
            return {"direction": "LONG", "strength": -z, "size": 1}
        return None