
"""
Parse the policy PDF -> chunk -> embed -> store in Chroma index.
Run this once before starting the app.
"""

import os
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb

INDEX_DIR = "index"
DATA_FILE = "data\For Task - Policy file.pdf"
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100


def chunk_text(text, page, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunk = text[start:end]
        chunks.append({"text": chunk, "page": page})
        start += size - overlap
    return chunks


def main():
    # load pdf
    reader = PdfReader(DATA_FILE)
    all_chunks = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        if not text:
            continue
        chunks = chunk_text(text, i)
        all_chunks.extend(chunks)

    # init Chroma
    client = chromadb.PersistentClient(path=INDEX_DIR)
    collection = client.get_or_create_collection("policy")

    # embeddings model
    model = SentenceTransformer("all-MiniLM-L6-v2")

    # insert into db
    for idx, chunk in enumerate(all_chunks):
        emb = model.encode(chunk["text"]).tolist()
        collection.add(
            ids=[f"chunk_{idx}"],
            documents=[chunk["text"]],
            embeddings=[emb],
            metadatas=[{"page": chunk["page"]}],
        )
    print(f"✅ Indexed {len(all_chunks)} chunks into {INDEX_DIR}/policy")


if __name__ == "__main__":
    main()
