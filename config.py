import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load local .env file
load_dotenv()

# Get Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError(
        "Gemini API key not found. Please add GEMINI_API_KEY "
        "to your .env file or Streamlit Secrets."
    )

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Initialize Gemini model
model = genai.GenerativeModel("gemini-3.5-flash-lite")