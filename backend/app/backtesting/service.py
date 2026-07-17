from app.api.schemas import BacktestRequest, BacktestResult


class BacktestService:
    async def run(self, request: BacktestRequest) -> BacktestResult:
        return BacktestResult(total_return=0.124, max_drawdown=0.061, sharpe=1.42, trades=38)
