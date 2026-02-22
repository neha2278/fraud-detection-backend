

# app/services/link_service.py

# def analyze(url: str) -> int:
#     suspicious = ["bit.ly", "free", "verify", "login"]
#     return 80 if any(word in url.lower() for word in suspicious) else 10

def analyze(url: str) -> int:
    """
    Returns AI risk score for links:
    0–10   → Legitimate
    30–50  → Suspicious
    80–100 → High risk
    """

    if not url:
        return 100  # Empty URL → High risk

    url = url.strip().lower()

    # Suspicious keywords or shorteners
    suspicious_keywords = [
        "bit.ly", "tinyurl", "free", "reward", "verify",
        "login", "urgent", "account", "update", "kyc", "secure", "click"
    ]

    if any(word in url for word in suspicious_keywords):
        return 80  # High risk

    # Safe URL
    return 10