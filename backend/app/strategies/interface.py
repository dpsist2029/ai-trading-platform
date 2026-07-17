from abc import ABC, abstractmethod
from typing import Any

import pandas as pd


class StrategyInterface(ABC):
    @abstractmethod
    def generate_signal(self, features: pd.DataFrame) -> dict[str, Any]: ...

    @abstractmethod
    def entry(self, signal: dict[str, Any]) -> bool: ...

    @abstractmethod
    def exit(self, signal: dict[str, Any]) -> bool: ...

    @abstractmethod
    def stoploss(self, entry_price: float, context: dict[str, Any]) -> float: ...

    @abstractmethod
    def takeprofit(self, entry_price: float, context: dict[str, Any]) -> float: ...

    @abstractmethod
    def size(self, equity: float, risk_per_trade: float, stop_distance: float) -> float: ...
