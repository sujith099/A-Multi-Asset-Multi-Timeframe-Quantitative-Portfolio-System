from dataclasses import dataclass
from typing import Any, Callable, List, Optional
import queue


@dataclass
class Event:
    type: str
    payload: Any


@dataclass
class MarketDataEvent(Event):
    symbol: str
    timeframe: str
    timestamp: Any


@dataclass
class SignalEvent(Event):
    symbol: str
    direction: str  # "LONG" or "SHORT" or "FLAT"
    strength: float
    timestamp: Any


@dataclass
class OrderEvent(Event):
    symbol: str
    side: str  # "BUY" or "SELL"
    size: float
    timestamp: Any


@dataclass
class FillEvent(Event):
    symbol: str
    side: str
    size: float
    price: float
    timestamp: Any


class EventEngine:
    """Simple event loop for dispatching events to handlers."""

    def __init__(self) -> None:
        self._queue: "queue.Queue[Event]" = queue.Queue()
        self._handlers: List[Callable[[Event], None]] = []

    def register_handler(self, handler: Callable[[Event], None]) -> None:
        self._handlers.append(handler)

    def put(self, event: Event) -> None:
        self._queue.put(event)

    def run_once(self) -> Optional[Event]:
        if self._queue.empty():
            return None
        ev = self._queue.get()
        for h in self._handlers:
            h(ev)
        return ev

    def run_until_empty(self) -> None:
        while not self._queue.empty():
            self.run_once()