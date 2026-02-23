from fastapi import HTTPException
import re
from app.db.session import get_db
from sqlalchemy.orm import Session
from app.models.staff import Staff
from app.models.card_activation import CardActivation

def validate_UID_format(UID: str) -> bool:
    # UID should be in format "00:00:00:00:00:00:00"
    # should accept only 7 pairs of hex digits separated by colons, lower or upper case
    pattern = r'^([0-9A-Fa-f]{2}:){6}[0-9A-Fa-f]{2}$'
    return bool(re.match(pattern, UID))

def UID_already_exists(UID: str, db: Session) -> bool:
    # checks if UID already exists in the database, returns True if it exists, False otherwise
    query = db.query(CardActivation).filter(CardActivation.uid == UID)
    return query.first() is not None
