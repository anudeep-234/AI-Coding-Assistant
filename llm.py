import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("AIzaSyBmdiZTrqFqSIr2DTF3G49f0JqS_qJylbA")
)

MODEL = "gemini-2.0-flash"


def get_client():
    return client
