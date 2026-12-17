
import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from answer_schema import RAGAnswer
from retrieve import search


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=api_key)


def build_prompt(question, chunks):
    context = ""

    for chunk in chunks:
        context += (
            f"\nSource: {chunk['source']}\n"
            f"Chunk ID: {chunk['id']}\n"
            f"Content: {chunk['text']}\n"
        )

    prompt = f"""
You are a helpful RAG assistant.

Answer the question using ONLY the retrieved context.

Rules:
1. Do not use outside knowledge.
2. If the context does not contain enough information,
   return exactly: I don't know.
3. For a supported answer, provide citations.
4. Use only the exact source names and chunk IDs provided.
5. Never invent citations.
6. If the answer is "I don't know.", citations must be empty.

RETRIEVED CONTEXT:
{context}

USER QUESTION:
{question}
"""

    return prompt


def validate_citations(answer, chunks):
    available = {
        chunk["id"]: chunk["source"]
        for chunk in chunks
    }

    if answer.answer.strip().casefold() == "i don't know.":
        if answer.citations:
            raise ValueError("Refusal must have empty citations.")
        return

    if not answer.citations:
        raise ValueError("Supported answer must include citations.")

    for citation in answer.citations:
        expected_source = available.get(citation.chunk_id)

        if expected_source != citation.source:
            raise ValueError(
                f"Invalid citation: {citation.chunk_id}"
            )


def main():
    if len(sys.argv) < 2:
        print('Usage: uv run python ask.py "Your question"')
        return

    question = " ".join(sys.argv[1:]).strip()

    chunks = search(question, top_k=5)

    if not chunks:
        print("I don't know.")
        return

    prompt = build_prompt(question, chunks)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=RAGAnswer,
        ),
    )

    result = response.parsed

    if result is None:
        raise ValueError("Gemini did not return a valid structured response.")

    validate_citations(result, chunks)

    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
