from dataclasses import dataclass


@dataclass(frozen=True)
class RiskDecision:
    accepted: bool
    reason: str | None = None
    adjusted_quantity: float | None = None


@dataclass(frozen=True)
class RiskContext:
    equity: float
    daily_pnl: float
    current_drawdown: float
    open_exposure: float
    atr: float | None = None


class RiskEngine:
    def __init__(self, max_daily_loss: float = 0.03, max_drawdown: float = 0.15, max_exposure: float = 1.0) -> None:
        self.max_daily_loss = max_daily_loss
        self.max_drawdown = max_drawdown
        self.max_exposure = max_exposure

    def evaluate_order(self, quantity: float, price: float, context: RiskContext) -> RiskDecision:
        if context.daily_pnl <= -context.equity * self.max_daily_loss:
            return RiskDecision(False, "max_daily_loss")
        if context.current_drawdown >= self.max_drawdown:
            return RiskDecision(False, "drawdown_limit")
        order_exposure = quantity * price / context.equity
        if context.open_exposure + order_exposure > self.max_exposure:
            remaining = max(self.max_exposure - context.open_exposure, 0)
            return RiskDecision(True, "exposure_adjusted", remaining * context.equity / price)
        return RiskDecision(True, adjusted_quantity=quantity)

    @staticmethod
    def atr_stop(entry: float, atr: float, multiple: float = 2.0, side: str = "buy") -> float:
        return entry - multiple * atr if side == "buy" else entry + multiple * atr
