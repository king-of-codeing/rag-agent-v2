---
title: RAG Agent v2
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: "6.0.0"
app_file: app.py
pinned: false
license: mit
---

# RAG Agent v2 - Citation Edition

A retrieval-augmented Q&A agent over your documents with inline citations and an expandable Sources panel.

## Stack
- Embeddings: sentence-transformers/all-MiniLM-L6-v2
- Vector store: ChromaDB (local persistence)
- LLM: Groq llama-3.1-8b-instant
- UI: Gradio 6.x

## What's new vs v1
- Inline citations [1], [2] in every answer
- Expandable Sources accordion with doc name, page, snippet
- Stricter grounding prompt - refuses out-of-scope questions

## Local development
1. Create venv and install deps
2. Add GROQ_API_KEY to .env
3. Run python ingest.py
4. Run python app.py