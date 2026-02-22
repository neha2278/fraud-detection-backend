

# app/models/scan_model.py
from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from app.models.database import Base
from sqlalchemy.sql import func
import pytz

IST = pytz.timezone("Asia/Kolkata")

class ScanHistory(Base):
    __tablename__ = "scan_history"

    id = Column(Integer, primary_key=True, index=True)
    input_type = Column(String, nullable=False)        # SMS, QR, UPI, Link
    content = Column(Text, nullable=False)            # OCR text or URL
    behavior_score = Column(Integer, default=0)
    ai_score = Column(Integer, default=0)
    risk = Column(String, nullable=False)
    gemini_response = Column(Text, nullable=True)     # Store raw Gemini JSON
    # created_at = Column(DateTime, default=datetime.utcnow)
    created_at = Column(
    DateTime,
    default=lambda: datetime.now(IST)
)