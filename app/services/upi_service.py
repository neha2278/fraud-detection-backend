# import re

# def validate(upi_id: str):
#     pattern = r"^[\w.-]+@[\w]+$"
#     if not re.match(pattern, upi_id):
#         return 90
#     if "free" in upi_id.lower():
#         return 70
#     return 10

# import re

# # Trusted / common UPI providers in India
# TRUSTED_UPI_PROVIDERS = [
#     "oksbi", "okaxis", "okhdfcbank", "okicici",
#     "ybl", "ibl", "upi", "axl", "paytm"
# ]

# def validate(upi_id: str) -> int:
#     """
#     Returns AI risk score for a UPI ID.
#     LOWER score = safer
#     """

#     if not upi_id:
#         return 90  # empty input is risky

#     upi_id = upi_id.strip().lower()

#     # ✅ Standard UPI ID format check
#     pattern = r"^[a-z0-9.\-_]{2,}@[a-z]{2,}$"
#     if not re.match(pattern, upi_id):
#         return 80  # invalid format

#     handle = upi_id.split("@")[-1]

#     # ✅ Trusted bank / PSP handles → VERY SAFE
#     if handle in TRUSTED_UPI_PROVIDERS:
#         return 5

#     # ⚠️ Suspicious keywords
#     suspicious_keywords = ["free", "reward", "win", "cashback", "offer"]
#     if any(word in upi_id for word in suspicious_keywords):
#         return 70

#     # ⚠️ Unknown but valid UPI
#     return 25

# import re

# # Trusted Indian bank UPI handles
# TRUSTED_UPI_HANDLES = {
#     "oksbi", "okhdfcbank", "okicici", "okaxis",
#     "ybl", "ibl", "upi", "paytm"
# }

# # Scam indicators
# SUSPICIOUS_KEYWORDS = {
#     "free", "reward", "cashback", "win", "lottery",
#     "bonus", "urgent", "verify", "claim"
# }

# def validate(upi_id: str) -> int:
#     """
#     Returns AI risk score:
#     0–10   → Legitimate
#     30–50  → Suspicious
#     80–100 → High risk
#     """

#     if not upi_id:
#         return 100  # Empty input

#     upi_id = upi_id.strip().lower()

#     # Strict UPI regex
#     upi_pattern = r"^[a-z0-9.\-_]{2,50}@[a-z]{2,20}$"
#     if not re.match(upi_pattern, upi_id):
#         return 90  # Invalid format

#     username, handle = upi_id.split("@")

#     # ✅ Trusted bank handle → VERY LOW RISK
#     if handle in TRUSTED_UPI_HANDLES:
#         return 5

#     # 🚨 Suspicious keywords in UPI ID
#     if any(word in upi_id for word in SUSPICIOUS_KEYWORDS):
#         return 80

#     # ⚠ Unknown handle but valid format
#     return 30

import re

TRUSTED_UPI_HANDLES = {
    "oksbi", "okhdfcbank", "okicici",
    "okaxis", "ybl", "ibl", "upi", "paytm"
}

SUSPICIOUS_KEYWORDS = {
    "free", "reward", "cashback", "win",
    "lottery", "bonus", "urgent", "verify", "claim"
}

def validate(upi_id: str) -> int:
    """
    AI Risk Score:
    0–10   → Legitimate
    30–50  → Suspicious
    80–100 → High risk
    """

    if not upi_id:
        return 100

    upi_id = upi_id.strip().lower()

    upi_pattern = r"^[a-z0-9.\-_]{2,50}@[a-z]{2,20}$"
    if not re.match(upi_pattern, upi_id):
        return 90

    username, handle = upi_id.split("@")

    # ✅ Trusted bank → VERY SAFE
    if handle in TRUSTED_UPI_HANDLES:
        return 5

    # 🚨 Scam-style UPI names
    if any(word in username for word in SUSPICIOUS_KEYWORDS):
        return 80

    # ⚠ Unknown but valid
    return 30