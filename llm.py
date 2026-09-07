import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY not found. Make sure it's set in your .env file "
        "as GOOGLE_API_KEY=your_key_here"
    )

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash"


def get_client():
    return client