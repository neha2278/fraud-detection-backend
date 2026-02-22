# def calculate_risk(behavior_score, ai_score):
#     total = behavior_score + ai_score
#     if total <= 25:
#         return "LOW RISK"
#     elif total <= 60:
#         return "MEDIUM RISK"
#     else:
#         return "LOW RISK"

def calculate_risk(behavior_score: float, ai_score: float) -> str:
    """
    Calculate risk category based on behavior and AI scores.
    """
    total = behavior_score + ai_score

    if total <= 25:
        return "LOW"
    elif total <= 60:
        return "MEDIUM"
    else:
        return "HIGH"