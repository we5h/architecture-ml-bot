#!/usr/bin/env python3
"""
api.py — REST API интерфейс для RAG-бота на локальной модели (FastAPI).

Запуск:
    uvicorn api:app --port 8000

Запрос:
    curl -X POST http://localhost:8000/ask \
         -H "Content-Type: application/json" \
         -d '{"query": "Кто такой Кейл Дрейвен?"}'
"""

from fastapi import FastAPI
from pydantic import BaseModel

from Task4_rag_bot import Retriever, LocalLLM, answer

app = FastAPI(title="QuantumForge RAG Bot (local)")

# Модель и индекс загружаются один раз при старте сервиса
retriever = Retriever()
llm = LocalLLM()


class Question(BaseModel):
    query: str


@app.post("/ask")
def ask(q: Question):
    result = answer(q.query, retriever, llm)
    return {"query": q.query, "answer": result}


@app.get("/health")
def health():
    return {"status": "ok"}
