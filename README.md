# Google ADK Multi-Agent System

A complete production-grade multi-agent system utilizing Google ADK, Neo4j (Aura Free), MCP (Model Context Protocol), and deployed on Google Cloud Run via FastAPI.

## Architecture

1. **API Layer**: FastAPI with OpenTelemetry, JWT Auth, and Redis Rate Limiting.
2. **Orchestrator Agent**: Google ADK-powered supervisor that routes queries to child agents.
3. **Knowledge Graph Agent**: Uses Neo4j Cypher to execute multi-hop reasoning over the graph.
4. **MCP Tool Agent**: Dynamically executes tools using Model Context Protocol.
5. **Response Synthesizer**: Merges Graph and MCP tool data using Gemini 1.5.
6. **Validation Agent**: Assesses final answers for hallucinations before returning to the user.

## Setup Instructions

### Prerequisites
- Python 3.11+
- Docker & Docker Compose
- Google AI Studio Account (for Gemini API Key)
- Neo4j Aura Free Account

### Local Development

1. **Clone & Install Dependencies:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Environment Configuration:**
   Copy `.env.example` to `.env` and fill in your keys:
   ```bash
   cp .env.example .env
   ```
   - Add your `GEMINI_API_KEY`
   - Add your `NEO4J_URI`, `NEO4J_USER`, and `NEO4J_PASSWORD`

3. **Run Services with Docker:**
   ```bash
   docker-compose up -d
   ```
   *This starts the API on port 8000 and a local Redis container.*

4. **Initialize Knowledge Graph:**
   ```bash
   python scripts/schema_init.py
   python scripts/seed_graph.py
   ```

### Running Tests
```bash
pytest tests/
```

### Deployment to Google Cloud Run

1. Ensure you have the `gcloud` CLI installed and authenticated.
2. Execute the deployment script:
   ```bash
   bash scripts/deploy.sh
   ```

## Folder Structure
- `api/`: FastAPI configuration and endpoints.
- `agents/`: The Google ADK agents for orchestration, graph, mcp, synthesis, and validation.
- `graph/`: Neo4j connection and schema initialization.
- `mcp/`: Tooling client interacting with standard MCP servers.
- `observability/`: OpenTelemetry setup.
- `orchestration/`: Redis checkpointing and rate limiting.
- `security/`: JWT Authentication.
- `scripts/`: Helpers for database seeding and deployment.

## API Documentation
Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

You can also import the provided Postman collection from `docs/postman_collection.json`.
