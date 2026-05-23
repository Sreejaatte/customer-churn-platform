from fastapi import APIRouter
from app.schemas.churn import ChurnRequest
from app.services.predict_service import predict_churn

router = APIRouter()

@router.post("/churn")
async def churn_prediction(payload: ChurnRequest):
    prediction = predict_churn(payload)

    return {
        "prediction": prediction,
        "message": "Prediction generated successfully"
    }
