#!/usr/bin/env python3
"""
query_index.py

Поиск по векторному индексу FAISS.
Преобразует запрос в эмбеддинг той же моделью и находит ближайшие чанки.

Использование:
    python query_index.py "Кто отец Кейла Дрейвена?"
    python query_index.py "Что такое Synth Flux?" --top-k 3
"""

import sys
import pickle
import argparse

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

INDEX_FILE = "faiss.index"
META_FILE = "chunks_meta.pkl"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def load_index():
    index = faiss.read_index(INDEX_FILE)
    with open(META_FILE, "rb") as f:
        chunks = pickle.load(f)
    return index, chunks


def search(query, index, chunks, model, top_k=3):
    """Ищет top_k ближайших чанков к запросу."""
    q_emb = model.encode([query], normalize_embeddings=True)
    q_emb = np.asarray(q_emb, dtype="float32")
    scores, indices = index.search(q_emb, top_k)

    results = []
    for score, idx in zip(scores[0], indices[0]):
        chunk = chunks[idx]
        results.append({
            "score": float(score),
            "source": chunk["source"],
            "title": chunk["title"],
            "chunk_id": chunk["chunk_id"],
            "text": chunk["text"],
        })
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("query", help="Поисковый запрос")
    parser.add_argument("--top-k", type=int, default=3)
    args = parser.parse_args()

    model = SentenceTransformer(MODEL_NAME)
    index, chunks = load_index()

    print(f"Запрос: {args.query}\n")
    results = search(args.query, index, chunks, model, args.top_k)

    for i, r in enumerate(results, 1):
        print(f"--- Результат {i} (score={r['score']:.3f}) ---")
        print(f"Источник: {r['source']} | Заголовок: {r['title']}")
        print(f"Текст: {r['text'][:200]}...")
        print()


if __name__ == "__main__":
    main()
