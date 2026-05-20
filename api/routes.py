from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import Dict, Any, List
from security.auth import get_current_user
from orchestration.redis_client import check_rate_limit
from agents.orchestrator import OrchestratorAgent

router = APIRouter()
orchestrator = OrchestratorAgent()

class QueryRequest(BaseModel):
    query: str
    session_id: str = "default"

class QueryResponse(BaseModel):
    response: str
    sources: List[Dict[str, Any]]
    execution_time_ms: float

@router.get("/health", tags=["System"])
async def health_check():
    return {"status": "healthy", "components": ["api", "redis", "neo4j", "agents"]}

@router.post("/query", response_model=QueryResponse, tags=["Agents"])
async def process_query(
    request: QueryRequest,
    user: dict = Depends(get_current_user)
):
    # Rate Limiting check based on user or session
    if not await check_rate_limit(f"rate_limit:{user.get('sub', 'anonymous')}"):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded"
        )
        
    try:
        # Pass to the Orchestrator Agent
        result = await orchestrator.process_request(request.query, request.session_id)
        return QueryResponse(
            response=result.get("final_answer", "No answer generated."),
            sources=result.get("sources", []),
            execution_time_ms=result.get("execution_time_ms", 0.0)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Agent orchestration failed: {str(e)}"
        )

@router.get("/agents", tags=["System"])
async def agent_status():
    return {
        "orchestrator": "active",
        "knowledge_graph": "active",
        "mcp_tool": "active",
        "synthesizer": "active",
        "validator": "active"
    }

@router.get("/graph/status", tags=["System"])
async def graph_status():
    from graph.neo4j_client import get_neo4j_client
    client = get_neo4j_client()
    status = client.verify_connectivity()
    return {"neo4j_connected": status}
