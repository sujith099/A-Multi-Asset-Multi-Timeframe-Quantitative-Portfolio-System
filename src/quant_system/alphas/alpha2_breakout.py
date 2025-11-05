from .base import AlphaBase
from typing import Dict, Any, Optional


class AlphaBreakout(AlphaBase):
    name = "alpha_2_breakout"

    def __init__(self, lookback: int = 20) -> None:
        self.lookback = lookback
        self.highs = []
        self.lows = []

    def on_bar(self, symbol: str, timeframe: str, bar: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        self.highs.append(bar.get("high", 0.0))
        self.lows.append(bar.get("low", 0.0))
        if len(self.highs) < self.lookback:
            return None
        if bar.get("close", 0.0) > max(self.highs[-self.lookback:]):
            return {"direction": "LONG", "strength": 1.0, "size": 1}
        if bar.get("close", 0.0) < min(self.lows[-self.lookback:]):
            return {"direction": "SHORT", "strength": 1.0, "size": 1}
        return None