from pydantic import BaseModel

class ActivationRequest(BaseModel):
    UID: str
    staff_id: str

