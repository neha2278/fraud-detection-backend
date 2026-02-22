def analyze(text: str):
    urgency = ["urgent", "immediately", "now", "blocked"]
    score = 0
    for word in urgency:
        if word in text.lower():
            score += 25
    return min(score, 100)