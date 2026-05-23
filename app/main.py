from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

from app.api.routes.predict import router as predict_router
from app.api.routes.auth import router as auth_router

app = FastAPI(title="Customer Churn Intelligence Platform")

Instrumentator().instrument(app).expose(app)

app.include_router(auth_router, prefix="/api/v1/auth")
app.include_router(predict_router, prefix="/api/v1/predict")

@app.get("/health")
def health():
    return {"status": "healthy"}
