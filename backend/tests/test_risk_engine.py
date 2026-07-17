from app.risk.engine import RiskContext, RiskEngine


def test_risk_rejects_daily_loss() -> None:
    engine = RiskEngine(max_daily_loss=0.03)
    decision = engine.evaluate_order(10, 100, RiskContext(equity=10000, daily_pnl=-400, current_drawdown=0, open_exposure=0))
    assert decision.accepted is False
    assert decision.reason == "max_daily_loss"


def test_risk_adjusts_exposure() -> None:
    engine = RiskEngine(max_exposure=0.5)
    decision = engine.evaluate_order(100, 100, RiskContext(equity=10000, daily_pnl=0, current_drawdown=0, open_exposure=0.25))
    assert decision.accepted is True
    assert decision.reason == "exposure_adjusted"
    assert decision.adjusted_quantity == 25
