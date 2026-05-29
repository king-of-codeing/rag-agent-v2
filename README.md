\---

title: RAG Agent v2

emoji: 📚

colorFrom: blue

colorTo: purple

sdk: gradio

sdk\_version: 6.0.0

app\_file: app.py

pinned: false

\---



\# RAG Agent v2 — Citation Edition



A retrieval-augmented Q\&A agent over your documents with \*\*inline citations\*\* and an \*\*expandable Sources panel\*\*.



\## Stack

\- \*\*Embeddings:\*\* `sentence-transformers/all-MiniLM-L6-v2`

\- \*\*Vector store:\*\* ChromaDB (local persistence)

\- \*\*LLM:\*\* Groq `llama-3.1-8b-instant`

\- \*\*UI:\*\* Gradio 5.x



\## Run locally

```powershell

python -m venv venv

venv\\Scripts\\Activate.ps1

pip install -r requirements.txt

\# add your GROQ\_API\_KEY to .env

python ingest.py

python app.py

