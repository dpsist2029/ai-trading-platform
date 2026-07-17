from abc import ABC, abstractmethod
from collections.abc import AsyncIterator
from typing import Any


class BrokerAdapter(ABC):
    @abstractmethod
    async def connect(self) -> None: ...

    @abstractmethod
    async def disconnect(self) -> None: ...

    @abstractmethod
    async def get_balance(self) -> dict[str, float]: ...

    @abstractmethod
    async def get_positions(self) -> list[dict[str, Any]]: ...

    @abstractmethod
    async def place_order(self, order: dict[str, Any]) -> dict[str, Any]: ...

    @abstractmethod
    async def modify_order(self, order_id: str, changes: dict[str, Any]) -> dict[str, Any]: ...

    @abstractmethod
    async def cancel_order(self, order_id: str) -> None: ...

    @abstractmethod
    async def get_orders(self) -> list[dict[str, Any]]: ...

    @abstractmethod
    async def stream_ticks(self, symbols: list[str]) -> AsyncIterator[dict[str, Any]]: ...
