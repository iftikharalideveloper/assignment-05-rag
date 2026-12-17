
import pytest

from retrieve import search


def test_search_returns_top_five():
    results = search("What is Python?", top_k=5)

    assert len(results) == 5


def test_results_have_required_fields():
    results = search("What is Python?", top_k=5)

    for result in results:
        assert "id" in result
        assert "source" in result
        assert "text" in result
        assert "score" in result


def test_results_are_sorted_by_similarity():
    results = search("What is Python?", top_k=5)

    scores = [result["score"] for result in results]

    assert scores == sorted(scores, reverse=True)


def test_empty_question_is_rejected():
    with pytest.raises(ValueError):
        search("")


def test_invalid_top_k_is_rejected():
    with pytest.raises(ValueError):
        search("What is Python?", top_k=0)
