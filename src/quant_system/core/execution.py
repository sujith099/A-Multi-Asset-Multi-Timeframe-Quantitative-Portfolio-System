from .event_engine import OrderEvent, FillEvent, EventEngine
from .broker import BrokerBase, Order


class ExecutionHandler:
    def __init__(self, engine: EventEngine, broker: BrokerBase) -> None:
        self.engine = engine
        self.broker = broker

    def on_order(self, event: OrderEvent) -> None:
        if event.type != "ORDER":
            return
        order = Order(symbol=event.symbol, side=event.side, size=event.size)
        resp = self.broker.place_order(order)
        fill = FillEvent(
            type="FILL",
            payload=resp,
            symbol=event.symbol,
            side=event.side,
            size=event.size,
            price=event.payload.get("price", event.payload.get("close", 0.0)),
            timestamp=event.timestamp,
        )
        self.engine.put(fill)