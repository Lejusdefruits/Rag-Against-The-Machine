# Rag-Against-The-Machine

A Retrieval-Augmented Generation engine in Python — **work in progress**.

## Goal

Index a private document archive, retrieve the most relevant chunks with hybrid
search (dense vectors + BM25), and answer questions with sourced context.

## Stack

LangChain · ChromaDB · DSPy · Transformers · BM25S — see `pyproject.toml`.

## Usage

```bash
make install   # uv sync
make run       # python src/main.py (fire CLI: index / search / answer / evaluate)
make lint      # flake8 + mypy
```

## Status

Early scaffolding: the pydantic data models and the archive-chunking pipeline
are in place; indexing, hybrid retrieval and answer generation are being built.
