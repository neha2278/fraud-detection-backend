def detect_fraud(text: str):
    scam_words = ["kyc", "verify", "click", "account"]
    matches = sum(word in text.lower() for word in scam_words)
    return matches * 20


