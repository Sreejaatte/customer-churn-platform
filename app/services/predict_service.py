import numpy as np

def predict_churn(payload):
    score = (
        payload.monthly_charges * 0.3
        + payload.total_charges * 0.2
        - payload.tenure * 0.1
    )

    prediction = 1 if score > 100 else 0

    return prediction
