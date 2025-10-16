# config/settings.py

import os
from dotenv import load_dotenv

# Load environment variables from the .env file in the project root
load_dotenv()

# --- API Configuration ---
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# --- AI Configuration ---
AI_CONFIG = {
    "model_name": "gemini-2.5-pro",
    "temperature": 0.7,
}

# --- Validation ---
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is not set. Please add it to your .env file.")