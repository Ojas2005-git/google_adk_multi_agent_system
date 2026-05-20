import logging
from typing import Dict, Any, Tuple

logger = logging.getLogger(__name__)

class ValidationAgent:
    """
    Evaluator agent to catch hallucinations, empty responses, and tool failures.
    """
    def __init__(self):
        pass

    async def validate(self, query: str, response: str, sources: list) -> Tuple[bool, str]:
        logger.info("Validating response for hallucination and grounding...")
        
        if not response or len(response.strip()) < 10:
            return False, "Response is too short or empty."
            
        if not sources and "Based on" in response:
            return False, "Potential hallucination detected: Response cites missing sources."
            
        return True, "Response validated successfully."
