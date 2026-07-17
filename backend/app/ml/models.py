from dataclasses import dataclass
from typing import Any

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, roc_auc_score

from app.ml.interface import ModelInterface


@dataclass
class SklearnDirectionModel(ModelInterface):
    model: Any = None

    def __post_init__(self) -> None:
        self.model = self.model or RandomForestClassifier(n_estimators=200, random_state=42)

    def train(self, features: pd.DataFrame, target: pd.Series) -> None:
        self.model.fit(features, target)

    def validate(self, features: pd.DataFrame, target: pd.Series) -> dict[str, float]:
        prediction = self.model.predict(features)
        probabilities = self.model.predict_proba(features)[:, 1]
        return {"accuracy": accuracy_score(target, prediction), "roc_auc": roc_auc_score(target, probabilities)}

    def predict(self, features: pd.DataFrame) -> pd.DataFrame:
        probabilities = self.model.predict_proba(features)[:, 1]
        return pd.DataFrame({"direction": ["up" if value >= 0.5 else "down" for value in probabilities], "confidence": probabilities})

    def save(self, path: str) -> None:
        import joblib

        joblib.dump(self.model, path)

    def load(self, path: str) -> None:
        import joblib

        self.model = joblib.load(path)

    def evaluate(self, features: pd.DataFrame, target: pd.Series) -> dict[str, Any]:
        return self.validate(features, target)
