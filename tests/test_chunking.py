import pytest

from src.chunking import chunk_text


def test_empty_text_gives_no_chunks():
    assert chunk_text("   \n  ") == []


def test_short_text_is_one_chunk():
    assert chunk_text("hello world", size=800) == ["hello world"]


def test_long_text_is_split_with_overlap():
    text = " ".join(f"word{i}" for i in range(500))
    chunks = chunk_text(text, size=200, overlap=20)
    assert len(chunks) > 1
    assert all(len(c) <= 200 for c in chunks)
    assert text.startswith(chunks[0])
    assert text.endswith(chunks[-1])
    assert chunks[0][-10:] in chunks[1]


def test_bad_sizes_raise():
    with pytest.raises(ValueError):
        chunk_text("abc", size=10, overlap=10)
