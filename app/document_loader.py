from pathlib import Path

DOCS_DIR = Path("data/documents")

def load_documents() -> list[str]:
    docs = []
    for file in DOCS_DIR.glob("*"):
        if file.is_file():
            docs.append(file.read_text(encoding="utf-8"))
    return docs
