#!/usr/bin/env python3
"""
build_index.py

Создаёт векторный индекс FAISS из базы знаний knowledge_base/.

Шаги:
1. Читает все .md документы из knowledge_base/.
2. Режет каждый документ на чанки (RecursiveCharacterTextSplitter).
3. Генерирует эмбеддинги каждого чанка моделью paraphrase-multilingual-MiniLM-L12-v2.
4. Сохраняет FAISS-индекс (faiss.index) и метаданные (chunks_meta.pkl).

Модель эмбеддингов: sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
  - репозиторий: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
  - размер эмбеддинга: 384
"""

import os
import time
import pickle

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter

KNOWLEDGE_DIR = "../Task2/knowledge_base"
INDEX_FILE = "faiss.index"
META_FILE = "chunks_meta.pkl"
MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

# Параметры чанкинга: ~60-80 слов на чанк с перекрытием для сохранения контекста
CHUNK_SIZE = 400          # символов
CHUNK_OVERLAP = 80        # символов перекрытия между соседними чанками


def load_documents(directory):
    """Читает все .md файлы из директории. Возвращает список (filename, text)."""
    docs = []
    for fname in sorted(os.listdir(directory)):
        if fname.endswith(".md"):
            path = os.path.join(directory, fname)
            with open(path, encoding="utf-8") as f:
                docs.append((fname, f.read()))
    return docs


def chunk_documents(docs):
    """Режет документы на чанки, сохраняя метаданные (источник, позиция, заголовок)."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    chunks = []
    for fname, text in docs:
        # Заголовок = первая строка документа (# Название)
        title = text.split("\n", 1)[0].lstrip("# ").strip()
        pieces = splitter.split_text(text)
        for i, piece in enumerate(pieces):
            chunks.append({
                "chunk_id": f"{fname}::{i}",
                "source": fname,
                "title": title,
                "position": i,
                "text": piece,
            })
    return chunks


def main():
    print(f"Загрузка модели эмбеддингов: {MODEL_NAME}")
    model = SentenceTransformer(MODEL_NAME)
    dim = model.get_sentence_embedding_dimension()
    print(f"Размер эмбеддинга: {dim}")

    docs = load_documents(KNOWLEDGE_DIR)
    print(f"Загружено документов: {len(docs)}")

    chunks = chunk_documents(docs)
    print(f"Получено чанков: {len(chunks)}")

    texts = [c["text"] for c in chunks]

    start = time.time()
    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        normalize_embeddings=True,   # нормализация → косинусное сходство через inner product
    )
    elapsed = time.time() - start
    print(f"Генерация эмбеддингов заняла: {elapsed:.2f} сек")

    embeddings = np.asarray(embeddings, dtype="float32")

    # IndexFlatIP — точный поиск по inner product (= косинус для нормализованных векторов)
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)
    print(f"В индекс добавлено векторов: {index.ntotal}")

    faiss.write_index(index, INDEX_FILE)
    with open(META_FILE, "wb") as f:
        pickle.dump(chunks, f)

    print(f"Индекс сохранён: {INDEX_FILE}")
    print(f"Метаданные сохранены: {META_FILE}")
    print(f"\nИтого: {len(docs)} документов → {len(chunks)} чанков за {elapsed:.2f} сек")


if __name__ == "__main__":
    main()
