# ai/client.py

import google.generativeai as genai
from config.settings import GOOGLE_API_KEY, AI_CONFIG

def get_ai_model():
    """
    Initializes and returns a GenerativeModel instance based on the application's configuration.
    """
    # Configure the generative AI library with the API key
    genai.configure(api_key=GOOGLE_API_KEY)

    # Set up the generation configuration
    generation_config = {
        "temperature": AI_CONFIG["temperature"],
        # Add other parameters like "top_p", "top_k" here if needed
    }

    # Initialize the GenerativeModel
    model = genai.GenerativeModel(
        model_name=AI_CONFIG["model_name"],
        generation_config=generation_config,
        # safety_settings=... (can be added later)
    )
    
    return model