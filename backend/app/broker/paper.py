from collections.abc import AsyncIterator
from random import random
from typing import Any
from uuid import uuid4

from app.broker.interface import BrokerAdapter


class PaperBrokerAdapter(BrokerAdapter):
    def __init__(self) -> None:
        self.connected = False
        self.orders: list[dict[str, Any]] = []

    async def connect(self) -> None:
        self.connected = True

    async def disconnect(self) -> None:
        self.connected = False

    async def get_balance(self) -> dict[str, float]:
        return {"cash": 100_000.0, "equity": 100_000.0}

    async def get_positions(self) -> list[dict[str, Any]]:
        return []

    async def place_order(self, order: dict[str, Any]) -> dict[str, Any]:
        accepted = {**order, "id": str(uuid4()), "status": "accepted"}
        self.orders.append(accepted)
        return accepted

    async def modify_order(self, order_id: str, changes: dict[str, Any]) -> dict[str, Any]:
        for order in self.orders:
            if order["id"] == order_id:
                order.update(changes)
                return order
        raise KeyError(order_id)

    async def cancel_order(self, order_id: str) -> None:
        for order in self.orders:
            if order["id"] == order_id:
                order["status"] = "cancelled"
                return
        raise KeyError(order_id)

    async def get_orders(self) -> list[dict[str, Any]]:
        return self.orders

    async def stream_ticks(self, symbols: list[str]) -> AsyncIterator[dict[str, Any]]:
        while True:
            for symbol in symbols:
                yield {"symbol": symbol, "price": 100 + random(), "volume": 1_000 * random()}
