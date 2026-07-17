# Production Architecture

## Backend

FastAPI exposes REST and WebSocket APIs. Domain modules are isolated so broker integrations, risk logic, model training, and execution workflows can evolve independently.

## Data Flow

1. Market data ingestion stores candles, order book data, funding rates, open interest, news, and economic events.
2. Feature engineering normalizes OHLCV and alternative data.
3. Indicator engine computes SMA, EMA, VWAP, MACD, RSI, ATR, ADX, SuperTrend, OBV, CMF, MFI, Ichimoku, volume profile, and microstructure features.
4. ML/DL/RL models generate direction, price, volatility, trend, expected return, and confidence.
5. Ensemble engine calibrates and combines predictions through weighted voting or stacking.
6. Risk engine enforces ATR stops, trailing stops, position sizing, Kelly caps, VaR/CVaR, drawdown, daily loss, correlation, and exposure controls.
7. Execution engine maps accepted orders to broker adapters.
8. Dashboard receives REST snapshots and WebSocket updates.

## Live Trading Gate

Live trading should remain disabled unless all checks pass: broker certification, secret management, audit logging, kill switch, risk rule coverage, replay tests, and supervised rollout.
