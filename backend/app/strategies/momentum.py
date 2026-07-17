from typing import Any

import pandas as pd

from app.strategies.interface import StrategyInterface


class MomentumStrategy(StrategyInterface):
    def generate_signal(self, features: pd.DataFrame) -> dict[str, Any]:
        latest = features.iloc[-1]
        side = "buy" if latest["ema_20"] > latest["sma_20"] and latest["rsi_14"] < 70 else "sell"
        return {"symbol": latest.get("symbol", "UNKNOWN"), "side": side, "confidence": 0.62}

    def entry(self, signal: dict[str, Any]) -> bool:
        return signal["confidence"] >= 0.6

    def exit(self, signal: dict[str, Any]) -> bool:
        return signal["confidence"] < 0.45

    def stoploss(self, entry_price: float, context: dict[str, Any]) -> float:
        return entry_price - 2 * float(context.get("atr", 0))

    def takeprofit(self, entry_price: float, context: dict[str, Any]) -> float:
        return entry_price + 3 * float(context.get("atr", 0))

    def size(self, equity: float, risk_per_trade: float, stop_distance: float) -> float:
        return 0 if stop_distance <= 0 else equity * risk_per_trade / stop_distance
