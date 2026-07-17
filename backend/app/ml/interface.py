from abc import ABC, abstractmethod
from typing import Any

import pandas as pd


class ModelInterface(ABC):
    @abstractmethod
    def train(self, features: pd.DataFrame, target: pd.Series) -> None: ...

    @abstractmethod
    def validate(self, features: pd.DataFrame, target: pd.Series) -> dict[str, float]: ...

    @abstractmethod
    def predict(self, features: pd.DataFrame) -> pd.DataFrame: ...

    @abstractmethod
    def save(self, path: str) -> None: ...

    @abstractmethod
    def load(self, path: str) -> None: ...

    @abstractmethod
    def evaluate(self, features: pd.DataFrame, target: pd.Series) -> dict[str, Any]: ...
