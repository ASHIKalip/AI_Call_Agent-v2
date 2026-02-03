from fastapi import FastAPI
from app.api.routes.health import router as health_router

app=FastAPI(title="AI Call Agent")

app.include_router(health_router)

