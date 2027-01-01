# Enterprise QA Automation AI Agent

A production-oriented starter platform for QA teams: FastAPI, JWT authentication, LangGraph orchestration, retrieval-augmented generation (RAG), test-case analysis, execution-result summarization, and a pluggable vector store.

## Features
- FastAPI REST API with JWT access tokens and hashed passwords
- LangGraph workflow with guarded tool execution and deterministic fallback
- RAG over uploaded QA documents using ChromaDB
- QA tools: test-case generation, failure triage, defect draft creation, run summary
- SQLite for local users and audit events (replaceable with PostgreSQL)
- Pydantic validation, structured logging, health endpoint
- Pytest coverage for auth primitives, QA tools and API health
- Dockerfile and docker-compose

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs

Register:
```bash
curl -X POST http://127.0.0.1:8000/auth/register -H "Content-Type: application/json" -d '{"email":"qa@example.com","password":"ChangeMe123!"}'
```
Login at `/auth/login` and use the returned access token as `Authorization: Bearer <token>`.

## API
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health |
| POST | `/auth/register` | Register |
| POST | `/auth/login` | Login |
| POST | `/agent/ask` | Ask the LangGraph QA agent |
| POST | `/qa/generate-test-cases` | Generate test cases |
| POST | `/qa/analyze-failure` | Failure triage and defect draft |
| POST | `/qa/summarize-run` | Summarize test execution JSON |
| POST | `/knowledge/ingest` | Index a QA text document |
| GET | `/knowledge/search?q=...` | Retrieve relevant knowledge |

## Configuration
See `.env.example`. `OPENAI_API_KEY` is optional. Without it, the agent uses deterministic local fallback responses. With a key, LangGraph calls the configured chat model.

## Security before production
- Replace `SECRET_KEY` and store it in a secret manager.
- Use HTTPS, rate limiting, CORS allow-lists, and a managed database.
- Add refresh-token rotation/revocation before exposing long-lived sessions.
- Restrict document ingestion and scan uploaded files.
- Review generated test cases and defect drafts; they are suggestions, not executed changes.
- Use least-privilege CI credentials. Never commit API keys.
