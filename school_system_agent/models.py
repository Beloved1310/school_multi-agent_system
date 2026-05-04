import os
from dotenv import load_dotenv
from google.adk.models.google_llm import Gemini
from google.genai import Client, types
from pydantic import BaseModel, Field

class TeacherResponse(BaseModel):
    topic: str = Field(description="The main topic of the answer")
    facts: list[str] = Field(description="A list of factual points answering the question")
    confidence_score: float = Field(description="Confidence score from 0.0 to 1.0")

load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))
DEFAULT_MODEL_NAME = os.getenv('DEFAULT_MODEL', 'gemini-2.5-flash')

def get_default_model():
    return Gemini(
        model=DEFAULT_MODEL_NAME,
        retry_options=types.HttpRetryOptions(
            attempts=4,
            http_status_codes=[429, 500, 502, 503, 504]
        )
    )
