from pypdf import PdfReader
from pathlib import Path


def load(folder):
    docs = []

    for p in sorted(Path(folder).iterdir()):
        if p.suffix in (".txt", ".md"):
            text = p.read_text(encoding="utf-8")

            docs.append({"source": p.name, "text": text})

        elif p.suffix == ".pdf":
            for i, page in enumerate(PdfReader(p).pages, start=1):
                docs.append({
                    "source": f"{p.name} p{i}",
                    "text": page.extract_text() or ""
                })

    return docs


# documents = load("docs")
# print(documents)
