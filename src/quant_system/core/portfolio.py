from dataclasses import dataclass, field
from typing import Dict


@dataclass
class Position:
    symbol: str
    size: float = 0.0
    avg_price: float = 0.0


@dataclass
class PortfolioManager:
    positions: Dict[str, Position] = field(default_factory=dict)
    cash: float = 100000.0

    def update_fill(self, symbol: str, side: str, size: float, price: float) -> None:
        pos = self.positions.get(symbol, Position(symbol))
        if side == "BUY":
            total_cost = pos.avg_price * pos.size + price * size
            pos.size += size
            pos.avg_price = total_cost / pos.size if pos.size != 0 else 0.0
            self.cash -= price * size
        elif side == "SELL":
            pos.size -= size
            self.cash += price * size
        self.positions[symbol] = pos

    def total_value(self, last_prices: Dict[str, float]) -> float:
        equity = self.cash
        for sym, pos in self.positions.items():
            equity += pos.size * last_prices.get(sym, pos.avg_price)
        return equity