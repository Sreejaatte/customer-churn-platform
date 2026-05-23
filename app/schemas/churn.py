from pydantic import BaseModel

class ChurnRequest(BaseModel):
    tenure: int
    monthly_charges: float
    total_charges: float
    contract_type: int
