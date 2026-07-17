from datetime import datetime, timezone

from fastapi import APIRouter, Depends

from app.api.schemas import BacktestRequest, BacktestResult, OrderRequest, OrderResponse, PredictionResponse, SignalResponse
from app.auth.dependencies import current_user, require_roles
from app.backtesting.service import BacktestService
from app.broker.paper import PaperBrokerAdapter
from app.execution.engine import ExecutionEngine
from app.risk.engine import RiskContext, RiskEngine

router = APIRouter()


@router.get("/portfolio")
async def portfolio(_: object = Depends(current_user)) -> dict:
    return {"equity": 100000, "cash": 100000, "exposure": 0, "daily_pnl": 0}


@router.post("/orders", response_model=OrderResponse)
async def place_order(order: OrderRequest, _: object = Depends(require_roles("admin", "trader"))) -> OrderResponse:
    engine = ExecutionEngine(broker=PaperBrokerAdapter(), risk=RiskEngine())
    result = await engine.submit(
        order.model_dump(),
        RiskContext(equity=100_000, daily_pnl=0, current_drawdown=0, open_exposure=0),
    )
    return OrderResponse(
        id=str(result.get("id", "")),
        status=str(result.get("status", "rejected")),
        accepted=bool(result.get("accepted")),
        reason=result.get("reason"),
    )


@router.get("/positions")
async def positions(_: object = Depends(current_user)) -> list[dict]:
    return []


@router.get("/models")
async def models(_: object = Depends(current_user)) -> list[dict]:
    return [
        {"name": "RandomForest", "type": "ml", "status": "ready"},
        {"name": "LSTM", "type": "dl", "status": "planned"},
        {"name": "PPO", "type": "rl", "status": "planned"},
    ]


@router.get("/strategies")
async def strategies(_: object = Depends(current_user)) -> list[dict]:
    return [{"name": "Momentum EMA/RSI", "active": False}]


@router.post("/backtest", response_model=BacktestResult)
async def backtest(request: BacktestRequest, _: object = Depends(current_user)) -> BacktestResult:
    return await BacktestService().run(request)


@router.get("/paper")
async def paper(_: object = Depends(current_user)) -> dict:
    return {"enabled": True, "mode": "paper"}


@router.get("/live")
async def live(_: object = Depends(require_roles("admin"))) -> dict:
    return {"enabled": False, "mode": "live"}


@router.get("/risk")
async def risk(_: object = Depends(current_user)) -> dict:
    return {"max_daily_loss": 0.03, "max_drawdown": 0.15, "max_exposure": 1.0}


@router.get("/signals", response_model=list[SignalResponse])
async def signals(_: object = Depends(current_user)) -> list[SignalResponse]:
    return [SignalResponse(symbol="AAPL", side="buy", confidence=0.62, generated_at=datetime.now(timezone.utc))]


@router.get("/predictions", response_model=list[PredictionResponse])
async def predictions(_: object = Depends(current_user)) -> list[PredictionResponse]:
    return [PredictionResponse(symbol="AAPL", direction="up", confidence=0.68, expected_return=0.012, volatility=0.21)]


@router.get("/analytics")
async def analytics(_: object = Depends(current_user)) -> dict:
    return {"sharpe": 1.42, "sortino": 1.91, "max_drawdown": 0.061, "win_rate": 0.54}
