from dotenv import load_dotenv
import os
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv('GOOGLE_API_KEY'))

models_to_test = [
    'gemini-1.5-flash',
    'gemini-1.5-pro',
    'gemini-2.0-flash',
    'gemini-flash-latest',
    'gemini-pro-latest'
]

for model in models_to_test:
    try:
        response = client.models.generate_content(model=model, contents="Hello, are you available?")
        print(f"✅ {model}: OK")
    except Exception as e:
        print(f"❌ {model}: {e}")
