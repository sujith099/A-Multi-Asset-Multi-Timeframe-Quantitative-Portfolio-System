from .base import AlphaBase
from typing import Dict, Any, Optional


class AlphaOrderbook(AlphaBase):
    name = "alpha_5_orderbook"

    def __init__(self, imbalance_threshold: float = 0.2) -> None:
        self.imbalance_threshold = imbalance_threshold

    def on_bar(self, symbol: str, timeframe: str, bar: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        bid = bar.get("bid_size", 0.0)
        ask = bar.get("ask_size", 0.0)
        total = bid + ask
        if total == 0:
            return None
        imbalance = (bid - ask) / total
        if imbalance > self.imbalance_threshold:
            return {"direction": "LONG", "strength": imbalance, "size": 1}
        if imbalance < -self.imbalance_threshold:
            return {"direction": "SHORT", "strength": -imbalance, "size": 1}
        return None