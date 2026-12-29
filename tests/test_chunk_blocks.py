import pytest

from src.chunking import chunk_blocks


def test_empty_text_gives_no_chunks():
    assert chunk_blocks("") == []


def test_whole_paragraphs_are_kept_together():
    p1, p2, p3 = "A" * 300, "B" * 300, "C" * 300
    chunks = chunk_blocks("\n\n".join([p1, p2, p3]), size=800, overlap=100)
    assert chunks == [p1 + "\n\n" + p2, p3]


def test_overlap_repeats_last_small_block():
    a, b, c = "A" * 40, "B" * 40, "C" * 40
    chunks = chunk_blocks("\n\n".join([a, b, c]), size=100, overlap=50)
    assert chunks == [a + "\n\n" + b, b + "\n\n" + c]


def test_code_block_keeps_its_line_breaks():
    code = "SELECT 1\nFROM t;"
    chunks = chunk_blocks("Intro text\n\n" + code)
    assert code in chunks[0]


def test_oversized_block_is_split():
    text = " ".join(f"word{i}" for i in range(400))
    chunks = chunk_blocks(text, size=800, overlap=100)
    assert len(chunks) > 1
    assert all(len(c) <= 800 for c in chunks)


def test_bad_sizes_raise():
    with pytest.raises(ValueError):
        chunk_blocks("abc", size=10, overlap=10)
