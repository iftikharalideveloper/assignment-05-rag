# RAG v0 — Python Programming Knowledge Base

A Retrieval-Augmented Generation (RAG) system that answers questions using a collection of Python programming documentation.

The system retrieves relevant document chunks using semantic similarity, sends only the retrieved context to Google's Gemini model, and returns structured answers with source citations. If the available documents do not contain enough information, the system responds with **"I don't know."**

## Author & Contact

- **Name:** Iftikhar Ali
- **Email:** [iftikharali.developer@gmail.com]
- **GitHub Profile:** [https://github.com/iftikharalideveloper]
- **Project Repository:** [https://github.com/iftikharalideveloper/assignment-05-rag.git]
- **Project Demo Video:** [https://drive.google.com/file/d/1zpipwdsggF6a7WXhc3jTHsplIOdEQUE_/view?usp=sharing]

## Features

- Loads Markdown, text, and PDF documents.
- Splits documents into overlapping text chunks.
- Generates semantic embeddings using Sentence Transformers.
- Stores embeddings and chunk metadata locally.
- Retrieves the five most relevant chunks using cosine similarity.
- Uses Google Gemini to generate answers from retrieved context.
- Returns structured JSON containing answers and citations.
- Validates citation source names and chunk IDs.
- Refuses unsupported questions.
- Includes automated tests for chunking, retrieval, and citation validation.

## Architecture

The project follows two main stages.

### 1. Indexing Pipeline

`Documents → Loading → Chunking → Embeddings → Local Storage`

- Documents are loaded from the `docs/` directory.
- Text is divided into smaller chunks.
- Each chunk is converted into a numerical embedding.
- Embeddings and their corresponding metadata are saved locally.

### 2. Query Pipeline

`Question → Query Embedding → Semantic Retrieval → Top 5 Chunks → Gemini → Answer + Citations`

- The user's question is converted into an embedding.
- Cosine similarity is used to retrieve relevant chunks.
- The five highest-scoring chunks are passed to Gemini.
- Gemini generates a structured answer using the retrieved context.
- Citation validation checks that cited chunk IDs and source filenames match the retrieved chunks.

## Technology Stack

- **Python 3.13** — Core programming language
- **uv** — Python package and project management
- **Sentence Transformers** — Semantic embeddings
- **all-MiniLM-L6-v2** — Embedding model
- **NumPy** — Vector operations and similarity calculations
- **Google Gen AI SDK** — Gemini API integration
- **Pydantic** — Structured response validation
- **python-dotenv** — Environment variable loading
- **pytest** — Automated testing
- **pypdf** — PDF document loading

## Project Structure

```text
Assignment-05-RAG/
│
├── docs/
│   ├── python_basics.md
│   ├── python_variables_types.md
│   ├── python_control_flow.md
│   ├── python_functions.md
│   ├── python_data_structures.md
│   ├── python_modules_packages.md
│   ├── python_file_handling.md
│   ├── python_exceptions.md
│   ├── python_oop.md
│   └── python_virtual_environments.md
│
├── index/
│   ├── records.json
│   └── vectors.npy
│
├── tests/
│   ├── test_chunk.py
│   ├── test_citations.py
│   └── test_retrieval.py
│
├── .env.example
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
├── load.py
├── chunk.py
├── test_chunking.py
├── indexing.py
├── retrieve.py
├── answer_schema.py
├── ask.py
├── examples.md
└── README.md
```

## Requirements

- Python 3.13
- uv
- A Google Gemini API key

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Assignment-05-RAG
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your own Gemini API key.

**Security:** Never commit your actual `.env` file or expose your API key.

## Build the Local Index

### 1. Generate document chunks and metadata

```bash
uv run python test_chunking.py
```

### 2. Generate and save embeddings

```bash
uv run python indexing.py
```

These commands create:

- `index/records.json` — Chunk text and source metadata.
- `index/vectors.npy` — Corresponding embedding vectors.

The indexing process must be completed before running the query system.

## Ask Questions

Run the application:

```bash
uv run ask.py "What is Python?"
```

Another example:

```bash
uv run ask.py "What is a Python function?"
```

The system returns JSON containing an answer and its citations.

### Example Supported Response

```json
{
  "answer": "A Python function is a reusable block of code.",
  "citations": [
    {
      "source": "python_functions.md",
      "chunk_id": "python_functions.md#0"
    }
  ]
}
```

### Example Unsupported Response

If the requested information is not available in the knowledge base, the system returns:

```json
{
  "answer": "I don't know.",
  "citations": []
}
```

## Chunking Strategy

The project uses the following initial chunking configuration:

| Setting | Value |
|---|---:|
| Chunk size | 800 characters |
| Chunk overlap | 150 characters |
| Chunk step | 650 characters |

### Why 800 characters?

An 800-character chunk provides a manageable amount of document context while keeping individual chunks relatively focused.

### Why 150 characters of overlap?

Overlap preserves some surrounding context between consecutive chunks. This helps reduce information loss when a meaningful explanation crosses a chunk boundary.

These values are initial configuration choices, not universally optimal settings.

## Embedding and Retrieval

The project uses `sentence-transformers/all-MiniLM-L6-v2` to convert text into 384-dimensional embeddings.

Embeddings are normalized before storage. The query embedding is generated using the same model and normalization.

Cosine similarity is calculated using the dot product of normalized vectors:

```python
scores = vectors @ query_embedding
```

Results are sorted in descending order, and the five highest-scoring chunks are retrieved.

## Source Documents

The knowledge base contains ten Markdown documents based on the official Python 3.13 documentation:

1. Python Basics
2. Variables and Data Types
3. Control Flow
4. Functions
5. Data Structures
6. Modules and Packages
7. File Handling
8. Exceptions
9. Object-Oriented Programming
10. Virtual Environments

**Official Documentation:** https://docs.python.org/3.13/

## Structured Output and Citations

The Gemini response follows a Pydantic schema containing:

- `answer` — The generated answer.
- `citations` — A list of source filenames and chunk IDs.

Citation validation checks that each cited chunk was actually retrieved and that its source filename matches.

The system also checks that refusal responses do not contain citations.

## Testing

Run the complete automated test suite:

```bash
uv run python -m pytest -v
```

The current test suite contains **13 automated tests**, covering:

- Chunking validation
- Invalid chunk parameters
- Valid citation handling
- Invalid chunk ID rejection
- Incorrect source rejection
- Refusal citation validation
- Retrieval result count
- Retrieval result structure
- Similarity sorting
- Empty query rejection
- Invalid `top_k` rejection

## Example Questions

See [examples.md](examples.md) for five supported question-answer examples with citations and one unsupported-question refusal example.

## Limitations

- Answer quality depends on document quality and retrieval relevance.
- Character-based chunking can split words or sentences.
- The system retrieves a fixed number of chunks.
- Citation validation confirms that cited chunks were retrieved, but does not independently prove that every answer statement is fully supported by those chunks.
- Gemini API access requires a valid API key and internet connectivity.

## Security

- API keys are loaded from environment variables.
- `.env` must remain excluded from version control.
- Never publish private documents or credentials.

## License

This project was developed as an educational RAG implementation using Python documentation as its knowledge source.