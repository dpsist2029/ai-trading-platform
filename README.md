# AI Trading Platform

A production-oriented starter architecture for a multi-user AI trading platform with FastAPI, PostgreSQL, Redis, Celery, React, WebSockets, ML/DL/RL modules, backtesting, paper trading, broker adapters, and observability.

This repository is a scaffold, not financial advice and not a turnkey live-trading system. Live trading requires broker certification, security review, exchange compliance, and extensive risk testing.

## Architecture

```text
Market Data
  -> Feature Engineering
  -> Indicator Engine
  -> ML/DL/RL Models
  -> Ensemble Engine
  -> Risk Engine
  -> Execution Engine
  -> Broker Adapter
  -> Dashboard
```

## Quick Start

```bash
cp .env.example .env
docker compose up --build
```

Services:

- API: http://localhost:8000
- API docs: http://localhost:8000/docs
- Frontend: http://localhost:5173
- PostgreSQL: localhost:5432
- Redis: localhost:6379
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
- MLflow: http://localhost:5000

## Repository Layout

```text
backend/app/         FastAPI application and domain modules
frontend/src/        React dashboard
infra/               Prometheus configuration
.github/workflows/   CI pipeline
docs/                Architecture and rollout notes
```
