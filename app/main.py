from fastapi import FastAPI
from app.api.routes.health import router as health_router
from app.api.routes.auth import router as auth_router

app=FastAPI(title="AI Call Agent")

@app.get("/")
def root():
    return{"message": "AI Call Agent. see /docs"}

app.include_router(health_router)
app.include_router(calls_router)
app.include_router(auth_router)