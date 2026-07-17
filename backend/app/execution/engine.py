from app.broker.interface import BrokerAdapter
from app.risk.engine import RiskContext, RiskEngine


class ExecutionEngine:
    def __init__(self, broker: BrokerAdapter, risk: RiskEngine) -> None:
        self.broker = broker
        self.risk = risk

    async def submit(self, order: dict, context: RiskContext) -> dict:
        price = float(order.get("limit_price") or order.get("market_price") or 1)
        quantity = float(order["quantity"])
        decision = self.risk.evaluate_order(quantity=quantity, price=price, context=context)
        if not decision.accepted:
            return {"accepted": False, "status": "rejected", "reason": decision.reason}
        order["quantity"] = decision.adjusted_quantity or quantity
        placed = await self.broker.place_order(order)
        return {"accepted": True, **placed}
