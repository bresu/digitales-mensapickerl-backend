from fastapi import FastAPI, HTTPException, Depends

from app.models.card_activation import CardActivation
from app.services.activation import validate_UID_format
from app.schemas import ActivationRequest
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.security.authorization import is_staff
from app.services.activation import UID_already_exists


app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/health")
async def health():
    """Health check endpoint to verify that the service is running"""
    return {"status": "ok"}

@app.post("/activate")
async def activate_card(req: ActivationRequest, db: Session = Depends(get_db)):
    # # Validate staff credentials
    if not is_staff(req.staff_id, db):
        raise HTTPException(status_code=403, detail="Unauthorized")

    if not validate_UID_format(req.UID):
        raise HTTPException(status_code=400, detail="Invalid UID format")
        
    if UID_already_exists(req.UID, db):
        raise HTTPException(status_code=409, detail="UID already exists")
    
    new_activation = CardActivation(
        uid=req.UID,
        staff_id=req.staff_id,
        location="unknown"  # Placeholder, should be set based on request data
    )

    db.add(new_activation)
    db.commit()
    db.refresh(new_activation)
    return {"message": "Card activated successfully", "activation": {
        "uid": new_activation.uid,
        "activated_at": new_activation.activated_at,
        "staff_id": new_activation.staff_id,
        "location": new_activation.location,
        "active": new_activation.active
    }}
