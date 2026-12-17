import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


# Project paths
INDEX_DIR = Path("index")
RECORDS_PATH = INDEX_DIR / "records.json"
VECTORS_PATH = INDEX_DIR / "vectors.npy"

# Use the same embedding model that was used during indexing.
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# Load the model and saved index once when this module is imported.
model = SentenceTransformer(MODEL_NAME)

with RECORDS_PATH.open("r", encoding="utf-8") as file:
    records = json.load(file)

vectors = np.load(VECTORS_PATH)

# Validate that every chunk record has exactly one corresponding vector.
if len(records) != vectors.shape[0]:
    raise ValueError(
        f"Records/vectors mismatch: {len(records)} records "
        f"but {vectors.shape[0]} vectors."
    )

# Validate the embedding dimensions expected by this model.
expected_dimensions = model.get_embedding_dimension()
if vectors.ndim != 2 or vectors.shape[1] != expected_dimensions:
    raise ValueError(
        f"Unexpected vectors shape {vectors.shape}; expected "
        f"(number_of_records, {expected_dimensions})."
    )


def search(question: str, top_k: int = 5) -> list[dict]:
    """
    Return up to top_k most similar document chunks for a question.

    Each result contains: id, source, text, and similarity score.
    """
    if not isinstance(question, str) or not question.strip():
        raise ValueError("question must be a non-empty string.")

    if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k <= 0:
        raise ValueError("top_k must be a positive integer.")

    # Embed the question with the same model and normalization as the documents.
    query_embedding = model.encode(
        question,
        normalize_embeddings=True
    )

    # Because both document and query vectors are normalized,
    # their dot product is cosine similarity.
    scores = vectors @ query_embedding

    # Sort from highest similarity to lowest.
    sorted_indices = np.argsort(-scores)

    # Return no more than the number of available records.
    top_indices = sorted_indices[:top_k]

    results = []
    for idx in top_indices:
        record = records[int(idx)]

        results.append({
            "id": record["id"],
            "source": record["source"],
            "text": record["text"],
            "score": float(scores[idx]),
        })

    return results


if __name__ == "__main__":
    question = "What is Python?"

    results = search(question, top_k=5)

    print(f"Question: {question}")
    print(f"Retrieved chunks: {len(results)}")

    for result in results:
        print("\nSource:", result["source"])
        print("Chunk ID:", result["id"])
        print("Similarity:", result["score"])
        print("Text:", result["text"])
