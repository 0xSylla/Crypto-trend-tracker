# Twitter Bot — CT Engagement Engine

A personal Crypto Twitter engagement engine that monitors trending topics and KOL activity, generates contextual comments/QTs/originals via LLM, and serves them through a fast Tinder-style review dashboard.

## Quick Start

### Prerequisites
- Python 3.13+ (managed by [uv](https://docs.astral.sh/uv/))
- Node.js 20+ with [pnpm](https://pnpm.io/)

### Setup

```bash
# Clone and configure
cp .env.example .env
# Edit .env with your API keys

# Backend
cd backend
uv sync
uv run alembic upgrade head
uv run uvicorn src.main:app --reload --port 8000

# Frontend (new terminal)
cd frontend
pnpm install
pnpm dev --port 3000
```

### Access
- **Dashboard:** http://localhost:3000
- **API Docs:** http://localhost:8000/docs

## Project Structure

```
twitter-bot/
├── backend/    # Python (FastAPI + SQLite)
├── frontend/   # TypeScript (React + Vite + Tailwind)
└── .env        # API keys (not committed)
```
