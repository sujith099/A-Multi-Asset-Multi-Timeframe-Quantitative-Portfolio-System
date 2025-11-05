from typing import Dict, Any
from dataclasses import dataclass


@dataclass
class Order:
    symbol: str
    side: str
    size: float
    price: float | None = None


class BrokerBase:
    """Abstract broker interface with minimal methods."""

    def connect(self, **kwargs: Any) -> None:
        raise NotImplementedError

    def place_order(self, order: Order) -> Dict[str, Any]:
        raise NotImplementedError

    def cancel_order(self, order_id: str) -> None:
        raise NotImplementedError


class BinanceBrokerAdapter(BrokerBase):
    def connect(self, api_key: str = "", api_secret: str = "", base_url: str = "") -> None:
        # Stub: integrate with Binance Testnet SDK
        self.session = {"api_key": api_key, "api_secret": api_secret, "base_url": base_url}

    def place_order(self, order: Order) -> Dict[str, Any]:
        return {"status": "SIMULATED", "order": order.__dict__}

    def cancel_order(self, order_id: str) -> None:
        return None


class IBKRBrokerAdapter(BrokerBase):
    def connect(self, host: str = "", port: int = 7497, client_id: int = 1) -> None:
        self.session = {"host": host, "port": port, "client_id": client_id}

    def place_order(self, order: Order) -> Dict[str, Any]:
        return {"status": "SIMULATED", "order": order.__dict__}

    def cancel_order(self, order_id: str) -> None:
        return None


class ZerodhaBrokerAdapter(BrokerBase):
    def connect(self, api_key: str = "", access_token: str = "") -> None:
        self.session = {"api_key": api_key, "access_token": access_token}

    def place_order(self, order: Order) -> Dict[str, Any]:
        return {"status": "SIMULATED", "order": order.__dict__}

    def cancel_order(self, order_id: str) -> None:
        return None