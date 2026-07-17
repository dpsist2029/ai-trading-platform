# Implementation Roadmap

## Phase 1: Core Platform

- Database migrations and seed admin user
- Real user CRUD and RBAC policy matrix
- Broker credential vaulting
- Market data ingestion jobs
- Paper trading ledger

## Phase 2: Research and Backtesting

- VectorBT and Backtrader adapters
- Slippage, commission, liquidity, and latency models
- Walk forward and Monte Carlo runners
- Strategy builder persistence

## Phase 3: Models

- MLflow model registry
- RandomForest, XGBoost, LightGBM, CatBoost baselines
- LSTM, GRU, Transformer, TFT, TCN, NBEATS experiments
- Optuna hyperparameter optimization
- Probability calibration and stacking

## Phase 4: Live Operations

- Broker adapters
- Execution algorithms: TWAP, VWAP, iceberg, bracket, smart routing
- Prometheus dashboards and alerting
- Kill switch, audit trail, and compliance reports
