from app.db.session import get_db
from sqlalchemy.orm import Session
from app.models.staff import Staff

def is_staff(staff_id: str, db: Session) -> bool:
    # Placeholder for actual authorization logic
    # For example, you could check the user's roles and permissions in the database
    query = db.query(Staff).filter(Staff.id == staff_id)
    user = query.first()
    if not user:
        return False
    return True

