import logging
from typing import Dict, Any
from mcp.client import get_mcp_manager

logger = logging.getLogger(__name__)

class MCPToolAgent:
    """
    Agent responsible for tool discovery and execution via Model Context Protocol.
    """
    def __init__(self):
        self.mcp_manager = get_mcp_manager()

    async def execute(self, task_description: str) -> Dict[str, Any]:
        logger.info(f"MCP Tool Agent evaluating task: {task_description}")
        
        tool_to_call = "search_repos"
        args = {"query": "adk"}
        
        # Handle execution and retries
        max_retries = 3
        for attempt in range(max_retries):
            try:
                result = await self.mcp_manager.execute_tool(tool_to_call, args)
                if result.get("status") == "success":
                    return result
            except Exception as e:
                logger.warning(f"Tool execution failed attempt {attempt+1}: {e}")
                
        return {"status": "error", "message": "Max retries exceeded for tool execution."}
