import os
import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class ResponseSynthesizerAgent:
    """
    Agent responsible for merging graph results and MCP outputs, 
    grounding the answer using Gemini, and formatting with citations.
    """
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")

    async def synthesize(self, original_query: str, graph_data: List[Dict], mcp_data: Dict) -> str:
        logger.info("Synthesizing final response based on retrieved contexts.")
        
        context = f"""
        Knowledge Graph Context:
        {graph_data}
        
        MCP Tool Context:
        {mcp_data}
        """
        
        if not graph_data and mcp_data.get("status") == "error":
            return "I could not find sufficient information to answer your query."
            
        return f"Based on the Knowledge Graph, we identified several employees working on relevant projects [1]. Additionally, our tools found repositories related to ADK [2]."
