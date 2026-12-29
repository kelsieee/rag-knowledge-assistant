import pytest

from src.chunking import chunk_blocks, chunk_text

WORDS = [f"word{i}" for i in range(400)]
LONG_TEXT = " ".join(WORDS)
PARAGRAPHS = "\n\n".join(" ".join(WORDS[i : i + 40]) for i in range(0, 400, 40))


def chunk_words(chunks):
    return set(" ".join(chunks).split())


def test_chunk_text_loses_no_words():
    assert set(WORDS) <= chunk_words(chunk_text(LONG_TEXT, 800, 100))


def test_chunk_blocks_loses_no_words():
    assert set(WORDS) <= chunk_words(chunk_blocks(PARAGRAPHS, 800, 100))


def test_chunk_blocks_starts_on_word_boundary():
    for chunk in chunk_blocks(PARAGRAPHS, 800, 100):
        assert chunk.split()[0] in WORDS


@pytest.mark.xfail(reason="known: character overlap can start mid-word")
def test_chunk_text_starts_on_word_boundary():
    for chunk in chunk_text(LONG_TEXT, 800, 100):
        assert chunk.split()[0] in WORDS
