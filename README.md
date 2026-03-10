# NovaForge AI – Agentic Startup Intelligence Platform

Production-level Agentic AI platform where users enter a startup or project idea, and seven autonomous AI agents collaborate to generate a full strategic report including market research, validation, product roadmap, and investor pitch.

**Powered by Amazon Nova via Amazon Bedrock.**

## Architecture

```
User Input → Planner → Research → Market Analyst → Validation → Product Builder → Strategy → Pitch Deck → Report
```

### Features

- **AgentOrchestrator**: Sequential pipeline with structured I/O
- **Structured Output**: Each agent returns `{agent, summary, data}`
- **WebSocket Streaming**: Real-time `AGENT_START` / `AGENT_COMPLETE` events
- **BedrockClient**: Reusable client with retries and configurable temperature
- **Web Search Tool**: ResearchAgent uses DuckDuckGo for market context
- **Prompt Templates**: `backend/prompts/*.txt`
- **PostgreSQL Storage**: ideas, agent_outputs, reports

## Project Structure

```
novaforge/
├── backend/
│   ├── main.py
│   ├── config.py
│   ├── api/routes/
│   │   ├── generate.py      # POST /api/generate
│   │   └── websocket.py     # WS /api/ws/generate
│   ├── orchestrator/
│   │   └── agent_orchestrator.py
│   ├── agents/              # Legacy agents (orchestrator uses prompts)
│   ├── prompts/             # planner, research, analyst, validation, builder, strategy, pitch
│   ├── tools/
│   │   └── web_search.py    # DuckDuckGo search for ResearchAgent
│   ├── memory/
│   │   └── vector_store.py  # pgvector placeholder
│   ├── services/
│   │   └── bedrock_client.py
│   └── database/
│       ├── session.py
│       └── models.py
├── frontend/
│   ├── app/
│   │   ├── page.tsx         # Landing
│   │   ├── idea/page.tsx    # Idea input + live pipeline
│   │   └── results/page.tsx # Report dashboard
│   ├── components/
│   │   ├── AgentPipeline.tsx
│   │   ├── IdeaInput.tsx
│   │   ├── ReportTabs.tsx
│   │   ├── ReportSections.tsx
│   │   ├── ReportSkeleton.tsx
│   │   └── PipelineSkeleton.tsx
│   └── lib/
│       └── websocket.ts
└── README.md
```

## Setup

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL (optional; reports cached in sessionStorage without DB)
- AWS account with Bedrock + Nova Pro enabled

### Backend

```bash
cd novaforge/backend
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env: AWS credentials, DATABASE_URL (optional)
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd novaforge/frontend
npm install
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

### Environment Variables

**Backend (.env)**
- `DATABASE_URL` – PostgreSQL (e.g. `postgresql+asyncpg://postgres:postgres@localhost:5432/novaforge`)
- `AWS_REGION` – e.g. `us-east-1`
- `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`
- `BEDROCK_MODEL_ID` – default `amazon.nova-pro-v1:0`

**Frontend (.env.local)**
- `NEXT_PUBLIC_API_URL` – e.g. `http://localhost:8000`

## API

| Method  | Endpoint            | Description                            |
|---------|---------------------|----------------------------------------|
| POST    | `/api/generate`     | Sync pipeline, returns full report     |
| WebSocket | `/api/ws/generate` | Stream `AGENT_START`, `AGENT_COMPLETE`, `REPORT_COMPLETE` |
| GET     | `/api/reports/{id}` | Fetch stored report                    |

## Run Locally

```bash
# Terminal 1 – backend
cd novaforge/backend && uvicorn main:app --reload --port 8000

# Terminal 2 – frontend
cd novaforge/frontend && npm run dev
```

## UI

- Dark futuristic theme
- Glassmorphism cards
- Animated agent pipeline (Framer Motion)
- Real-time WebSocket progress
- Loading skeletons

## License

MIT
