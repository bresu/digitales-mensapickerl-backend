# app/models/card_activation.py
from sqlalchemy import String, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, timezone

from app.db.base import Base

class CardActivation(Base):
    __tablename__ = "card_activations"

    uid: Mapped[str] = mapped_column(String, primary_key=True, index=True)
    activated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    staff_id: Mapped[str] = mapped_column(String, index=True)
    location: Mapped[str] = mapped_column(String)
    active: Mapped[bool] = mapped_column(Boolean, default=True)