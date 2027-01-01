

import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# Locate the project root
BASE_DIR = Path(__file__).resolve().parents[1]

# Load environment variables from .env
load_dotenv(BASE_DIR / ".env")


# Read Gemini configuration
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.8-flash"
)


def generate_text(prompt: str) -> str:

    if not API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing from .env"
        )

    # Create Gemini client
    client = genai.Client(
        api_key=API_KEY
    )

    # Send prompt to Gemini
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError(
            "Gemini returned an empty response."
        )

    return response.text


if __name__ == "__main__":

    answer = generate_text(
        "Explain what an enterprise AI assistant does in two sentences."
    )

    print("\nGemini response:")
    print(answer)
