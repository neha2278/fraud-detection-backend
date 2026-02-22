

# import json
# import google.generativeai as genai
# from app.config import GEMINI_API_KEY

# # Configure Gemini
# genai.configure(api_key=GEMINI_API_KEY)

# # Correct fully-qualified model name
# model = genai.GenerativeModel("models/gemini-2.5-flash")

# def analyze_text(text: str):
#     """
#     Safe Gemini wrapper:
#     - Never crashes API
#     - Handles empty OCR text
#     - Handles Gemini API failure
#     - Parses JSON response safely
#     """

#     try:
#         # Handle empty or unreadable text
#         if not text or len(text.strip()) < 5:
#             return {
#                 "risk_score": 0,
#                 "category": "Unknown",
#                 "reason": "Insufficient text for analysis"
#             }

#         prompt = f"""
# You are a fraud detection AI.

# Analyze the message below and return:
# 1. Risk score (0–100)
# 2. Fraud category
# 3. Short reason

# Message:
# {text}

# Return ONLY valid JSON in this format:
# {{
#   "risk_score": number,
#   "category": "string",
#   "reason": "string"
# }}
# """

#         response = model.generate_content(prompt)

#         # Check response exists
#         if not response or not response.text:
#             return {
#                 "risk_score": 0,
#                 "category": "Unknown",
#                 "reason": "Gemini returned empty response"
#             }

#         # Clean text and parse JSON safely
#         cleaned = response.text.strip().strip("```").replace("json", "")
#         parsed = json.loads(cleaned)

#         return {
#             "risk_score": int(parsed.get("risk_score", 0)),
#             "category": parsed.get("category", "Unknown"),
#             "reason": parsed.get("reason", "No explanation")
#         }

#     except Exception as e:
#         return {
#             "risk_score": 0,
#             "category": "Error",
#             "reason": f"Gemini failed: {str(e)}"
#         }
import json
import google.generativeai as genai
from app.config import GEMINI_API_KEY

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Use fast model
model = genai.GenerativeModel("models/gemini-2.5-flash")


# =========================================================
# 1️⃣ FRAUD ANALYSIS FUNCTION (USED IN SCANS)
# =========================================================
def analyze_text(text: str):
    """
    AI Fraud Detection:
    - Returns risk_score (0–100)
    - Fraud category
    - Short reason
    - Safe error handling
    """

    try:
        if not text or len(text.strip()) < 5:
            return {
                "risk_score": 0,
                "category": "Unknown",
                "reason": "Insufficient text for analysis"
            }

        prompt = f"""
You are a fraud detection AI.

Analyze the message below and return:
1. Risk score (0–100)
2. Fraud category
3. Short reason

Message:
{text}

Return ONLY valid JSON in this format:
{{
  "risk_score": number,
  "category": "string",
  "reason": "string"
}}
"""

        response = model.generate_content(prompt)

        if not response or not response.text:
            return {
                "risk_score": 0,
                "category": "Unknown",
                "reason": "Gemini returned empty response"
            }

        # Clean Gemini output safely
        cleaned = (
            response.text.strip()
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        parsed = json.loads(cleaned)

        return {
            "risk_score": int(parsed.get("risk_score", 0)),
            "category": parsed.get("category", "Unknown"),
            "reason": parsed.get("reason", "No explanation")
        }

    except Exception as e:
        return {
            "risk_score": 0,
            "category": "Error",
            "reason": f"Gemini failed: {str(e)}"
        }


# =========================================================
# 2️⃣ CHATBOT FUNCTION (NEW)
# =========================================================
def generate_chatbot_reply(user_message: str):
    try:
        if not user_message or len(user_message.strip()) == 0:
            return "Please enter a valid question."

        prompt = f"""
You are an intelligent UPI Fraud Detection Assistant.

Your job:
- Give direct answers.
- If user shares UPI ID, check format validity.
- If user shares link, explain risk.
- If user asks about fraud, give practical steps.
- Keep response clear, structured, and professional.
- Do NOT give generic repeated tips.
- Be concise but helpful.

User Question:
{user_message}

Respond in this format:

Answer:
<direct answer>

Explanation:
<short reasoning>

Safety Advice:
<1-2 practical tips only>
"""

        response = model.generate_content(prompt)

        if not response or not response.text:
            return "Sorry, I couldn't analyze this properly."

        return response.text.strip()

    except Exception as e:
        return f"Chatbot error: {str(e)}"