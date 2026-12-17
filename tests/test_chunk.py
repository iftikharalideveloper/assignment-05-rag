
import pytest

from chunk import chunk


def test_basic_chunking():
    result = chunk("abcdefghij", size=4, overlap=1)

    assert result == ["abcd", "defg", "ghij"]


def test_chunks_respect_size():
    result = chunk("abcdefghij", size=4, overlap=1)

    assert all(len(piece) <= 4 for piece in result)


def test_invalid_size():
    with pytest.raises(ValueError):
        chunk("Hello world", size=0)


def test_invalid_overlap():
    with pytest.raises(ValueError):
        chunk("Hello world", size=4, overlap=4)
