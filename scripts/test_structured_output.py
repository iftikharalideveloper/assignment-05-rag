import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from answer_schema import RAGAnswer

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=(
        "Explain what Python is in one short sentence. "
        "No source documents were provided, so return an empty citations list."
    ),
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=RAGAnswer,
    ),
)

result = response.parsed

print(result.model_dump_json(indent=2))