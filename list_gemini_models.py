import google.generativeai as genai
from app.config import GEMINI_API_KEY

# Configure Gemini API
genai.configure(api_key=GEMINI_API_KEY)

# List available models
print("Available Gemini models:")
for m in genai.list_models():
    print(m.name)