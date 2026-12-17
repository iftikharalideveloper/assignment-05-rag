
import pytest

from ask import validate_citations
from answer_schema import RAGAnswer, Citation


@pytest.fixture
def chunks():
    return [
        {
            "id": "python_basics.md#0",
            "source": "python_basics.md",
            "text": "Python is a programming language."
        }
    ]


def test_valid_citation(chunks):
    answer = RAGAnswer(
        answer="Python is a programming language.",
        citations=[
            Citation(
                source="python_basics.md",
                chunk_id="python_basics.md#0"
            )
        ]
    )

    validate_citations(answer, chunks)


def test_invalid_chunk_id(chunks):
    answer = RAGAnswer(
        answer="Python is a programming language.",
        citations=[
            Citation(
                source="python_basics.md",
                chunk_id="python_basics.md#99"
            )
        ]
    )

    with pytest.raises(ValueError):
        validate_citations(answer, chunks)


def test_wrong_source(chunks):
    answer = RAGAnswer(
        answer="Python is a programming language.",
        citations=[
            Citation(
                source="wrong_file.md",
                chunk_id="python_basics.md#0"
            )
        ]
    )

    with pytest.raises(ValueError):
        validate_citations(answer, chunks)


def test_refusal_with_citation(chunks):
    answer = RAGAnswer(
        answer="I don't know.",
        citations=[
            Citation(
                source="python_basics.md",
                chunk_id="python_basics.md#0"
            )
        ]
    )

    with pytest.raises(ValueError):
        validate_citations(answer, chunks)
