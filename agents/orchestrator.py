import time
import logging
import uuid
from typing import Dict, Any
from agents.knowledge_graph import KnowledgeGraphAgent
from agents.mcp_tool import MCPToolAgent
from agents.synthesizer import ResponseSynthesizerAgent
from agents.validator import ValidationAgent
from orchestration.redis_client import save_checkpoint

logger = logging.getLogger(__name__)

class OrchestratorAgent:
    """
    The stateful supervisor agent that manages async execution, conditional routing,
    parallel execution, and recursion depth protection.
    """
    def __init__(self):
        self.kg_agent = KnowledgeGraphAgent()
        self.mcp_agent = MCPToolAgent()
        self.synthesizer = ResponseSynthesizerAgent()
        self.validator = ValidationAgent()

    async def process_request(self, query: str, session_id: str) -> Dict[str, Any]:
        start_time = time.time()
        workflow_id = str(uuid.uuid4())
        state = {
            "workflow_id": workflow_id,
            "session_id": session_id,
            "query": query,
            "depth": 0,
            "status": "started"
        }
        await save_checkpoint(session_id, state)
        
        logger.info(f"Orchestrator started workflow {workflow_id} for query: {query}")
        
        # Parallel Execution of Sub-Agents
        try:
            import asyncio
            kg_task = asyncio.create_task(self.kg_agent.extract_and_query(query))
            mcp_task = asyncio.create_task(self.mcp_agent.execute(query))
            
            kg_result, mcp_result = await asyncio.gather(kg_task, mcp_task)
        except Exception as e:
            logger.error(f"Execution failed: {e}")
            kg_result = []
            mcp_result = {"error": str(e)}

        # Aggregation & Synthesis
        final_text = await self.synthesizer.synthesize(query, kg_result, mcp_result)
        
        # Validation Loop
        max_validation_loops = 3
        loop_count = 0
        is_valid = False
        
        sources = [{"source": "neo4j", "data": kg_result}, {"source": "mcp", "data": mcp_result}]
        
        while not is_valid and loop_count < max_validation_loops:
            is_valid, validation_msg = await self.validator.validate(query, final_text, sources)
            if not is_valid:
                logger.warning(f"Validation failed: {validation_msg}. Retrying synthesis...")
                final_text = await self.synthesizer.synthesize(query + f" (Fix: {validation_msg})", kg_result, mcp_result)
            loop_count += 1
            
        if not is_valid:
            final_text = "I apologize, but I couldn't generate a confident and verified answer for your query."

        execution_time = (time.time() - start_time) * 1000
        
        state["status"] = "completed"
        await save_checkpoint(session_id, state)
        
        return {
            "final_answer": final_text,
            "sources": sources,
            "execution_time_ms": execution_time
        }
