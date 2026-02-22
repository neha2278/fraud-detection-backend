import re

def clean(text):
    return re.sub(r"[^a-zA-Z0-9 ]", "", text.lower())