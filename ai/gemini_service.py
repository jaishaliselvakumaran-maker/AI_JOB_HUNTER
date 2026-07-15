"""
ai/gemini_service.py

Google Gemini AI Service
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")


class GeminiService:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:

            raise Exception(
                "GEMINI_API_KEY not found in .env"
            )

        self.client = genai.Client(
            api_key=api_key
        )

        self.model = "gemini-3.5-flash"

    def generate(self, prompt):

        try:

            response = self.client.models.generate_content(

                model=self.model,

                contents=prompt

            )

            return response.text

        except Exception as e:

            return f"Gemini Error: {e}"