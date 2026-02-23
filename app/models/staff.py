# app/models/card_activation.py
from sqlalchemy import String, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, timezone

from app.db.base import Base

class Staff(Base):
    __tablename__ = "Staff"
    # Question what data we will have.
    id: Mapped[str] = mapped_column(String, primary_key=True, index=True)
    location: Mapped[str] = mapped_column(String)