from collections.abc import Callable
from typing import Any

import optuna


class OptimizationService:
    def optimize(self, objective: Callable[[optuna.Trial], float], trials: int = 50) -> dict[str, Any]:
        study = optuna.create_study(direction="maximize")
        study.optimize(objective, n_trials=trials)
        return {"best_value": study.best_value, "best_params": study.best_params}
