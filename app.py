from fastapi import FastAPI
from routes.boards import router as boards_router
from routes.metrics import router as metrics_router
from routes.chat import router as chat_router
from routes.reports import router as reports_router

app = FastAPI(title="Monday BI Agent")

app.include_router(boards_router, prefix="/api/v1", tags=["Boards"])
app.include_router(metrics_router, prefix="/api/v1", tags=["Metrics"])
app.include_router(chat_router, prefix="/api/v1", tags=["Chat"])
app.include_router(reports_router, prefix="/api/v1", tags=["Reports"])