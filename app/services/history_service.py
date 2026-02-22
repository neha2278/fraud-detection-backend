

from typing import Optional, Dict
from app.models.database import SessionLocal
from app.models.scan_model import ScanHistory

class HistoryService:
    @staticmethod
    def save_scan_history(
        input_type: str,
        content: str = "",
        behavior_score: float = 0.0,
        ai_score: float = 0.0,
        risk: str = "UNKNOWN",
        gemini_response: Optional[Dict] = None
    ) -> None:
        """
        Save scan details into the database.

        Parameters:
        - input_type: "IMAGE", "QR", "SMS", etc.
        - content: extracted text or QR/UPI/link content
        - behavior_score: numeric score from behavior analysis
        - ai_score: numeric score from AI detection
        - risk: "LOW", "MEDIUM", "HIGH" (or any string)
        - gemini_response: optional dictionary containing additional AI analysis
        """
        db = SessionLocal()
        try:
            history = ScanHistory(
                input_type=input_type,
                content=content,
                behavior_score=behavior_score,
                ai_score=ai_score,
                risk=risk,
                gemini_response=str(gemini_response) if gemini_response else None
            )
            db.add(history)
            db.commit()
        except Exception as e:
            db.rollback()
            print(f"[HistoryService] Failed to save scan: {e}")
        finally:
            db.close()

# Singleton object to use throughout the app
history_service = HistoryService()