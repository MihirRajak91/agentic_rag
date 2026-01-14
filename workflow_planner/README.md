# workflow-planner

Workflow planner with RAG-backed prompt assembly and an OpenAI Responses API client.

## Quick start

1) Create a virtual env and install deps

```bash
uv venv
uv pip install -e .
```

2) Copy env template

```bash
cp .env.example .env
```

3) Run the CLI

```bash
workflow-planner
```

4) Run the API

```bash
uvicorn workflow_planner.main:app --reload
```

## Indexing

```bash
python scripts/build_rag_index.py
```
