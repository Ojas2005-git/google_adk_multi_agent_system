import pytest
from agents.validator import ValidationAgent
import asyncio

@pytest.mark.asyncio
async def test_validator_detects_empty():
    validator = ValidationAgent()
    is_valid, msg = await validator.validate("query", "", [])
    assert not is_valid
    assert "empty" in msg

@pytest.mark.asyncio
async def test_validator_detects_hallucination():
    validator = ValidationAgent()
    is_valid, msg = await validator.validate("query", "Based on my sources, Alice works in HR.", [])
    assert not is_valid
    assert "hallucination" in msg.lower()

@pytest.mark.asyncio
async def test_validator_success():
    validator = ValidationAgent()
    is_valid, msg = await validator.validate("query", "Based on the graph, Bob manages ADK.", [{"source": "neo4j"}])
    assert is_valid
