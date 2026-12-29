def chunk_text(text: str, size: int = 800, overlap: int = 100) -> list[str]:
    """Split text into overlapping chunks, breaking at spaces where possible."""
    if size <= overlap:
        raise ValueError("size must be larger than overlap")
    text = " ".join(text.split())
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        if end < len(text):
            space = text.rfind(" ", start, end)
            if space > start + overlap:
                end = space
        chunks.append(text[start:end].strip())
        if end >= len(text):
            break
        start = end - overlap
    return chunks


def _joined_length(blocks: list[str]) -> int:
    return sum(len(b) for b in blocks) + 2 * max(len(blocks) - 1, 0)


def _overlap_tail(blocks: list[str], overlap: int) -> list[str]:
    tail: list[str] = []
    for block in reversed(blocks):
        if _joined_length([block] + tail) > overlap:
            break
        tail.insert(0, block)
    return tail


def chunk_blocks(text: str, size: int = 800, overlap: int = 100) -> list[str]:
    """Pack whole blocks (paragraphs, code) into chunks of up to `size` characters."""
    if size <= overlap:
        raise ValueError("size must be larger than overlap")
    blocks = [b.strip("\n") for b in text.split("\n\n") if b.strip()]
    chunks: list[str] = []
    current: list[str] = []
    for block in blocks:
        if len(block) > size:
            if current:
                chunks.append("\n\n".join(current))
                current = []
            chunks.extend(chunk_text(block, size, overlap))
            continue
        if current and _joined_length(current + [block]) > size:
            chunks.append("\n\n".join(current))
            current = _overlap_tail(current, overlap)
            if current and _joined_length(current + [block]) > size:
                current = []
        current.append(block)
    if current:
        chunks.append("\n\n".join(current))
    return chunks
