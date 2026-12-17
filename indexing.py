import json
import numpy as np

from pathlib import Path
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


with open("index/records.json", "r", encoding="utf-8") as f:
    records = json.load(f)

texts = [record["text"] for record in records]


embeddings = model.encode(
    texts,
    normalize_embeddings=True
)

# Verify records and embeddings alignment
if len(records) != embeddings.shape[0]:
    raise ValueError("Records and embeddings are misaligned.")

# Save embeddings
np.save("index/vectors.npy", embeddings)

print("Embeddings shape:", embeddings.shape)
print("Vectors saved successfully!")

# Load saved embeddings
loaded_vectors = np.load("index/vectors.npy")

if len(records) != len(loaded_vectors):
    raise ValueError("Records and vectors are not aligned!")

print("Records and vectors are aligned!")

print("Loaded vectors shape:", loaded_vectors.shape)
print("Vectors loaded successfully!")

print("Total records:", len(records))
print("Total texts:", len(texts))