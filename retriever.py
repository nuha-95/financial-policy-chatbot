
"""
Handles vector search from Chroma DB
"""

import chromadb
from sentence_transformers import SentenceTransformer

INDEX_DIR = "index"
_collection = None
_model = None


def _get_collection():
    global _collection
    if _collection is None:
        client = chromadb.PersistentClient(path=INDEX_DIR)
        _collection = client.get_or_create_collection("policy")
    return _collection


def _get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def retrieve(query, top_k=3):
    collection = _get_collection()
    model = _get_model()
    emb = model.encode(query).tolist()

    results = collection.query(query_embeddings=[emb], n_results=top_k)
    hits = []
    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        hits.append({"text": doc, "page": meta["page"]})
    return hits
