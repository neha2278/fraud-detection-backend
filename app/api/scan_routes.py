
from fastapi import APIRouter

from app.services import (
    ai_service,
    behavior_service,
    link_service,
    upi_service,
    gemini_service,
    history_service
)
from app.fraud_engine.risk_scoring import calculate_risk

from app.schemas.sms import SMSSCanRequest
from app.schemas.qr import QRScanRequest
from app.schemas.link import LinkScanRequest
from app.schemas.upi_schema import UPIScanRequest
from app.services.history_service import history_service
from app.services.user_explainer import get_user_explanation


# router = APIRouter()

# @router.post("/sms")
# async def scan_sms(request: SMSSCanRequest):
#     content = request.text.strip()

#     if not content:
#         return {"risk": "No input provided"}

#     # ------------------ FRAUD ANALYSIS ------------------
#     behavior_score = behavior_service.analyze(content)
#     ai_score = ai_service.detect_fraud(content)

#     # Determine risk
#     risk = calculate_risk(behavior_score, ai_score)
#     user_output = get_user_explanation("SMS",risk)
#     category = "Legitimate" if risk == "LOW" else "Suspicious" if risk == "MEDIUM" else "Fraud"

#     # ------------------ SAVE HISTORY ------------------
#     history_service.save_scan_history(
#         input_type="SMS",
#         content=content,
#         behavior_score=behavior_score,
#         ai_score=ai_score,
#         risk=risk
#     )
    
#     # ------------------ RESPONSE ------------------
#     return {
#         "input_type": "SMS",
#         "content": content[:200],
        
#         "risk": risk,
#         "category": category
#     }
router = APIRouter()

@router.post("/sms")
async def scan_sms(request: SMSSCanRequest):
    content = request.text.strip()

    if not content:
        return {"error": "No input provided"}

    # ------------------ FRAUD ANALYSIS ------------------
    behavior_score = behavior_service.analyze(content)
    ai_score = ai_service.detect_fraud(content)

    # ------------------ RISK CALCULATION ------------------
    risk = calculate_risk(behavior_score, ai_score)

    user_output = get_user_explanation("SMS", risk)

    category = (
        "Legitimate" if risk == "LOW"
        else "Suspicious" if risk == "MEDIUM"
        else "Fraud"
    )

    # ------------------ SAVE HISTORY ------------------
    history_service.save_scan_history(
        input_type="SMS",
        content=content,
        behavior_score=behavior_score,
        ai_score=ai_score,
        risk=risk
    )

    # ------------------ FINAL RESPONSE ------------------
    return {
        "input_type": "SMS",
        "content": content[:200],

        "risk": risk,
        "category": category,

        # 🔥 USER-FRIENDLY OUTPUT 
        "title": user_output.get("title"),
        "why": user_output.get("why"),
        "what_should_you_do": user_output.get("what_should_you_do")
    }
#can use after

# @router.post("/sms")
# async def scan_sms(request: SMSSCanRequest):
#     content = request.text.strip()

#     if not content:
#         return {"risk": "No input provided"}

#     behavior_score = behavior_service.analyze(content)
#     ai_score = ai_service.detect_fraud(content)
#     gemini_result = gemini_service.analyze_text(content)

#     risk = calculate_risk(behavior_score, ai_score)

#     history_service.save_scan_history(
#         input_type="SMS",
#         content=content,
#         behavior_score=behavior_score,
#         ai_score=ai_score,
#         risk=risk,
#         gemini_response=gemini_result
#     )

#     return {
#         "input_type": "SMS",
#         "text": content[:200],
#         "behavior_score": behavior_score,
#         "ai_score": ai_score,
#         "risk": risk,
#         "gemini_analysis": gemini_result
#     }


# @router.post("/qr")
# async def scan_qr(request: QRScanRequest):
#     qr_data = request.text.strip().lower()

#     if not qr_data:
#         return {"risk": "No input provided"}

#     behavior_score = 0
#     ai_score = ai_service.detect_fraud(qr_data)

#     # ---------- STANDARD UPI QR ----------
#     if qr_data.startswith("upi://pay"):
#         # Scam indicators inside UPI QR
#         scam_keywords = [
#             "verify", "verification", "kyc",
#             "urgent", "update", "reward",
#             "free", "claim", "login"
#         ]

#         contains_scam_terms = any(k in qr_data for k in scam_keywords)
#         contains_url = "url=" in qr_data or "http" in qr_data

#         # 🚨 FAKE / PHISHING UPI QR
#         if contains_scam_terms or contains_url:
#             risk = "HIGH"
#             category = "Fraud"
#             reason = "UPI QR contains scam indicators (verification / urgency / links)"
#             gemini_risk_score = 90

#         # ✅ GENUINE PAYMENT QR
#         else:
#             risk = "LOW"
#             category = "Legitimate"
#             reason = "Standard UPI payment QR detected"
#             gemini_risk_score = 5   # 🔥 OVERRIDE Gemini

#     # ---------- NON-UPI QR ----------
#     else:
#         gemini_result = gemini_service.analyze_text(qr_data)
#         risk = calculate_risk(behavior_score, ai_score)
#         category = (
#             "Legitimate" if risk == "LOW"
#             else "Suspicious" if risk == "MEDIUM"
#             else "Fraud"
#         )
#         reason = gemini_result.get("reason", "QR analysis completed")
#         gemini_risk_score = gemini_result.get("risk_score", 0)

#     # ---------- SAVE HISTORY ----------
#     history_service.save_scan_history(
#         input_type="QR",
#         content=qr_data,
#         behavior_score=behavior_score,
#         ai_score=ai_score,
#         risk=risk,
#         gemini_response={
#             "risk_score": gemini_risk_score,
#             "reason": reason
#         }
#     )

#     return {
#         "input_type": "QR",
#         "content": qr_data[:200],
#         "ai_score": ai_score,
#         "gemini_risk_score": gemini_risk_score,
#         "risk": risk,
#         "category": category,
#         "reason": reason
#     }
@router.post("/qr")
async def scan_qr(request: QRScanRequest):
    qr_data = request.text.strip().lower()

    if not qr_data:
        return {"risk": "No input provided"}

    behavior_score = 0
    ai_score = ai_service.detect_fraud(qr_data)

    # ---------- STANDARD UPI QR ----------
    if qr_data.startswith("upi://pay"):
        scam_keywords = [
            "verify", "verification", "kyc",
            "urgent", "update", "reward",
            "free", "claim", "login"
        ]

        contains_scam_terms = any(k in qr_data for k in scam_keywords)
        contains_url = "url=" in qr_data or "http" in qr_data

        if contains_scam_terms or contains_url:
            risk = "HIGH"
        else:
            risk = "LOW"

    # ---------- NON-UPI QR ----------
    else:
        risk = calculate_risk(behavior_score, ai_score)

    # ---------- USER FRIENDLY OUTPUT ----------
    user_output = get_user_explanation("QR", risk)

    category = (
        "Legitimate" if risk == "LOW"
        else "Suspicious" if risk == "MEDIUM"
        else "Fraud"
    )

    # ---------- SAVE HISTORY ----------
    history_service.save_scan_history(
        input_type="QR",
        content=qr_data,
        behavior_score=behavior_score,
        ai_score=ai_score,
        risk=risk
    )

    # ---------- RESPONSE ----------
    return {
        "input_type": "QR",
        "content": qr_data[:200],
        "risk": risk,
        "category": category,

        # 🔥 USER FRIENDLY DATA
        "title": user_output["title"],
        "why": user_output["why"],
        "what_should_you_do": user_output["what_should_you_do"]
    }
# -------------------- LINK SCAN --------------------


#CAN USE Code after 24 hrs

# @router.post("/link")
# async def scan_link(request: LinkScanRequest):
#     content = request.url.strip()

#     if not content:
#         return {"risk": "No input provided"}

#     behavior_score = behavior_service.analyze(content)
#     ai_score = link_service.analyze(content)

#     try:
#         gemini_result = gemini_service.analyze_text(content)
#         gemini_risk_score = gemini_result.get("risk_score", max(behavior_score, ai_score))
#         reason = gemini_result.get("reason", "Link analysis completed")
#     except Exception as e:
#         gemini_result = {}
#         gemini_risk_score = max(behavior_score, ai_score)
#         reason = f"Gemini unavailable: {str(e)}. Using AI/behavior heuristic"

#     risk = calculate_risk(behavior_score, ai_score)
#     category = "Legitimate" if risk == "LOW" else "Suspicious" if risk == "MEDIUM" else "Fraud"

#     history_service.save_scan_history(
#         input_type="LINK",
#         content=content,
#         behavior_score=behavior_score,
#         ai_score=ai_score,
#         risk=risk,
#         gemini_response=gemini_result
#     )

#     return {
#         "input_type": "LINK",
#         "content": content,
#         "behavior_score": behavior_score,
#         "ai_score": ai_score,
#         "gemini_risk_score": gemini_risk_score,
#         "risk": risk,
#         "category": category,
#         "reason": reason
#     }
# @router.post("/link")
# async def scan_link(request: LinkScanRequest):
#     content = request.url.strip()

#     if not content:
#         return {"risk": "No input provided"}

#     behavior_score = behavior_service.analyze(content)
#     ai_score = link_service.analyze(content)

#     risk = calculate_risk(behavior_score, ai_score)
#     category = "Legitimate" if risk == "LOW" else "Suspicious" if risk == "MEDIUM" else "Fraud"

#     history_service.save_scan_history(
#         input_type="LINK",
#         content=content,
#         behavior_score=behavior_score,
#         ai_score=ai_score,
#         risk=risk
#     )

#     return {
#         "input_type": "LINK",
#         "content": content,
#         "behavior_score": behavior_score,
#         "ai_score": ai_score,
#         "risk": risk,
#         "category": category
#     }

@router.post("/link")
async def scan_link(request: LinkScanRequest):
    content = request.url.strip()

    if not content:
        return {"risk": "No input provided"}

    # ------------------ ANALYSIS ------------------
    behavior_score = behavior_service.analyze(content)
    ai_score = link_service.analyze(content)

    # Determine risk level
    risk = calculate_risk(behavior_score, ai_score)
    category = "Legitimate" if risk == "LOW" else "Suspicious" if risk == "MEDIUM" else "Fraud"

    # Get user-friendly explanation
    user_output = get_user_explanation("LINK", risk)

    # ------------------ SAVE HISTORY ------------------
    history_service.save_scan_history(
        input_type="LINK",
        content=content,
        behavior_score=behavior_score,
        ai_score=ai_score,
        risk=risk
        
    )

    # ------------------ RESPONSE ------------------
    return {
        "input_type": "LINK",
        "content": content,
        "risk": risk,
        "category": category,
        "title": user_output["title"],
        "why": user_output["why"],
        "what_should_you_do": user_output["what_should_you_do"]
    }

# -------------------- UPI SCAN --------------------




# @router.post("/upi")
# async def scan_upi(request: UPIScanRequest):
#     content = request.upi_id.strip().lower()

#     if not content:
#         return {"risk": "No input provided"}

#     behavior_score = behavior_service.analyze(content)
#     ai_score = upi_service.validate(content)
#     gemini_result = gemini_service.analyze_text(content)

#     # -------- TRUSTED BANK HANDLES --------
#     TRUSTED_UPI_HANDLES = {
#         "oksbi", "okhdfcbank", "okicici",
#         "okaxis", "ybl", "ibl", "upi", "paytm"
#     }

#     handle = content.split("@")[-1] if "@" in content else ""

#     # ✅ TRUSTED BANK → FORCE SAFE
#     if handle in TRUSTED_UPI_HANDLES:
#         risk = "LOW"
#         category = "Legitimate"
#         reason = "Known bank-issued UPI ID detected"

#         # 🔒 Override Gemini noise
#         gemini_score = 0

#     else:
#         risk = calculate_risk(behavior_score, ai_score)
#         category = (
#             "Legitimate" if risk == "LOW"
#             else "Suspicious" if risk == "MEDIUM"
#             else "Fraud"
#         )
#         reason = gemini_result.get("reason", "UPI validation completed")
#         gemini_score = gemini_result.get("risk_score", 0)

#     history_service.save_scan_history(
#         input_type="UPI",
#         content=content,
#         behavior_score=behavior_score,
#         ai_score=ai_score,
#         risk=risk,
#         gemini_response=gemini_result
#     )

#     return {
#         "input_type": "UPI",
#         "content": content,
#         "behavior_score": behavior_score,
#         "ai_score": ai_score,
#         "gemini_risk_score": gemini_score,
#         "risk": risk,
#         "category": category,
#         "reason": reason
#     }
# @router.post("/upi")
# async def scan_upi(request: UPIScanRequest):
#     content = request.upi_id.strip().lower()

#     if not content:
#         return {"risk": "No input provided"}

#     # ---------- ANALYSIS SCORES ----------
#     behavior_score = behavior_service.analyze(content)
#     ai_score = upi_service.validate(content)
#     gemini_result = gemini_service.analyze_text(content)

#     # ---------- TRUSTED BANK HANDLES ----------
#     TRUSTED_UPI_HANDLES = {
#         "oksbi", "okhdfcbank", "okicici",
#         "okaxis", "ybl", "ibl", "upi", "paytm"
#     }

#     handle = content.split("@")[-1] if "@" in content else ""

#     # ---------- DETERMINE RISK ----------
#     if handle in TRUSTED_UPI_HANDLES:
#         # ✅ Force safe for known banks
#         risk = "LOW"
#         category = "Legitimate"
#         reason = "Known bank-issued UPI ID detected"
#         gemini_score = 0
#     else:
#         risk = calculate_risk(behavior_score, ai_score)
#         category = (
#             "Legitimate" if risk == "LOW"
#             else "Suspicious" if risk == "MEDIUM"
#             else "Fraud"
#         )
#         reason = gemini_result.get("reason", "UPI validation completed")
#         gemini_score = gemini_result.get("risk_score", 0)

#     # ---------- USER-FRIENDLY EXPLANATION ----------
#     user_explanation = get_user_explanation("UPI", risk)

#     # ---------- SAVE HISTORY ----------
#     history_service.save_scan_history(
#         input_type="UPI",
#         content=content,
#         behavior_score=behavior_score,
#         ai_score=ai_score,
#         risk=risk,
#         gemini_response=gemini_result
        
#     )

#     # ---------- RESPONSE ----------
#     return {
#         "input_type": "UPI",
#         "content": content,
#         "risk": risk,
#         "category": category,
#         "reason": reason,
#         "title": user_explanation["title"],
#         "why": user_explanation["why"],
#         "what_should_you_do": user_explanation["what_should_you_do"]
#     }

@router.post("/upi")
async def scan_upi(request: UPIScanRequest):
    content = request.upi_id.strip().lower()

    if not content:
        return {"risk": "No input provided"}

    # ------------------ FRAUD ANALYSIS ------------------
    behavior_score = behavior_service.analyze(content)
    ai_score = upi_service.validate(content)

    # -------- TRUSTED BANK HANDLES --------
    TRUSTED_UPI_HANDLES = {
        "oksbi", "okhdfcbank", "okicici",
        "okaxis", "ybl", "ibl", "upi", "paytm"
    }

    handle = content.split("@")[-1] if "@" in content else ""

    # ------------------ RISK LOGIC ------------------
    if handle in TRUSTED_UPI_HANDLES:
        risk = "LOW"
        category = "Legitimate"
    else:
        risk = calculate_risk(behavior_score, ai_score)
        category = (
            "Legitimate" if risk == "LOW"
            else "Suspicious" if risk == "MEDIUM"
            else "Fraud"
        )

    # ------------------ USER FRIENDLY OUTPUT ------------------
    user_output = get_user_explanation("UPI", risk)

    # ------------------ SAVE HISTORY ------------------
    history_service.save_scan_history(
        input_type="UPI",
        content=content,
        behavior_score=behavior_score,
        ai_score=ai_score,
        risk=risk
    )

    # ------------------ RESPONSE ------------------
    return {
        "input_type": "UPI",
        "content": content,
       
        "risk": risk,
        "category": category,

        # 🔥 USER EXPLANATION 
        "title": user_output["title"],
        "why": user_output["why"],
        "what_should_you_do": user_output["what_should_you_do"]
    }