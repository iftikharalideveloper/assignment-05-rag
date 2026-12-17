def chunk(text, size=800, overlap=150):

    if size <= 0:
        raise ValueError("size must be positive")

    if overlap < 0 or overlap >= size:
        raise ValueError("overlap must be between 0 and size")

    chunks = []
    start = 0

    while start < len(text):
        piece = text[start : start + size]
        chunks.append(piece)

        if start + size >= len(text):
            break

        start += size - overlap

    return [c.strip() for c in chunks if c.strip()]
