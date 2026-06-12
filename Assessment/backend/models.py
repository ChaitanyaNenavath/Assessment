from pydantic import BaseModel

class CarrierRequest(BaseModel):
    mc_number: str

class NegotiationRequest(BaseModel):
    load_id: str
    offer: float

class CallRecord(BaseModel):
    mc_number: str
    load_id: str
    outcome: str
    sentiment: str
    final_rate: float