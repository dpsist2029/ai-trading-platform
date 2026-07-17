from datetime import datetime

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str
    service: str


class OrderRequest(BaseModel):
    account_id: int = 1
    symbol: str
    side: str = Field(pattern="^(buy|sell)$")
    order_type: str = "market"
    quantity: float = Field(gt=0)
    limit_price: float | None = None
    stop_price: float | None = None


class OrderResponse(BaseModel):
    id: str
    status: str
    accepted: bool
    reason: str | None = None


class SignalResponse(BaseModel):
    symbol: str
    side: str
    confidence: float
    generated_at: datetime


class PredictionResponse(BaseModel):
    symbol: str
    direction: str
    confidence: float
    expected_return: float | None = None
    volatility: float | None = None


class BacktestRequest(BaseModel):
    strategy_name: str
    symbol: str
    initial_cash: float = 100_000
    commission_bps: float = 1.0
    slippage_bps: float = 2.0


class BacktestResult(BaseModel):
    total_return: float
    max_drawdown: float
    sharpe: float
    trades: int
