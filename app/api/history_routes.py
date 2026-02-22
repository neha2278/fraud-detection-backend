

# from fastapi import APIRouter
# from app.models.database import SessionLocal
# from app.models.scan_model import ScanHistory

# router = APIRouter()

# @router.get("/")
# def get_history():
#     db = SessionLocal()
#     scans = db.query(ScanHistory).all()  # fetch all saved scan records
#     result = []
#     for s in scans:
#         result.append({
#             "id": s.id,
#             "type": s.input_type,
#             "content": s.content,
#             "behavior_score": s.behavior_score,
#             "ai_score": s.ai_score,
#             "risk": s.risk,
#             "gemini": s.gemini_response
#         })
#     db.close()
#     return {"history": result}

from fastapi import APIRouter
from app.models.database import SessionLocal
from app.models.scan_model import ScanHistory

router = APIRouter()

@router.get("/")
def get_history():
    db = SessionLocal()

    scans = db.query(ScanHistory)\
              .order_by(ScanHistory.created_at.desc())\
              .all()

    result = []

    for s in scans:
        result.append({
            "id": s.id,
            "type": s.input_type,
            "content": s.content,
            "risk": s.risk,
            "created_at": s.created_at
        })

    db.close()

    return {"history": result}