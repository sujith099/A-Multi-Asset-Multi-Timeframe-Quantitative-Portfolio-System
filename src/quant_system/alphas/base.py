from typing import Dict, Any, Optional


class AlphaBase:
    name: str = "alpha_base"

    def on_bar(self, symbol: str, timeframe: str, bar: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Return signal dict or None. signal: {direction, strength, size}"""
        raise NotImplementedError