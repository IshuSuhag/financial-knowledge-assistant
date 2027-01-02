import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai


# Find the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from .env
load_dotenv(BASE_DIR / ".env")


# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )


# Initialize Gemini client
client = genai.Client(api_key=api_key)


# Send a test prompt
try:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Reply with one short sentence: Hello from my RAG project."
    )

    print("\nGemini API response:")
    print(response.text)

except Exception as e:
    print("\nGemini API request failed.")
    print("Error:", str(e))