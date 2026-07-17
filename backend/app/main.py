from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import router as api_router
from app.api.schemas import HealthResponse
from app.auth.router import router as auth_router
from app.core import get_settings
from app.logging_config import configure_logging
from app.monitoring.metrics import setup_metrics
from app.websocket.manager import ConnectionManager

settings = get_settings()
configure_logging(settings.log_level)
manager = ConnectionManager()

app = FastAPI(title=settings.app_name, version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth_router, prefix=settings.api_v1_prefix)
app.include_router(api_router, prefix=settings.api_v1_prefix)
setup_metrics(app)


@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok", service=settings.app_name)


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket) -> None:
    await manager.connect(websocket)
    try:
        while True:
            payload = await websocket.receive_json()
            await manager.broadcast({"type": "echo", "payload": payload})
    except WebSocketDisconnect:
        manager.disconnect(websocket)
