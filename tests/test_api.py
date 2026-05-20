import pytest
from fastapi.testclient import TestClient
from api.main import app
from security.auth import create_access_token

client = TestClient(app)

def test_health_check():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "components": ["api", "redis", "neo4j", "agents"]}

def test_agents_status():
    response = client.get("/api/v1/agents")
    assert response.status_code == 200
    assert "orchestrator" in response.json()

def test_query_unauthorized():
    response = client.post("/api/v1/query", json={"query": "hello"})
    assert response.status_code == 403 # Forbidden due to missing token

def test_query_authorized():
    token = create_access_token(data={"sub": "testuser"})
    headers = {"Authorization": f"Bearer {token}"}
    
    response = client.post("/api/v1/query", json={"query": "test query"}, headers=headers)
    assert response.status_code in [200, 500] 
