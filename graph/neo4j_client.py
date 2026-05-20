import os
import logging
from neo4j import GraphDatabase, AsyncGraphDatabase
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class Neo4jClient:
    def __init__(self):
        self.uri = os.getenv("NEO4J_URI", "neo4j://localhost:7687")
        self.user = os.getenv("NEO4J_USER", "neo4j")
        self.password = os.getenv("NEO4J_PASSWORD", "password")
        self.driver = None

    async def connect(self):
        if not self.driver:
            self.driver = AsyncGraphDatabase.driver(self.uri, auth=(self.user, self.password))
            logger.info("Connected to Neo4j")

    async def close(self):
        if self.driver:
            await self.driver.close()

    async def run_query(self, query: str, parameters: dict = None) -> List[Dict[str, Any]]:
        if not self.driver:
            await self.connect()
        
        async with self.driver.session() as session:
            try:
                result = await session.run(query, parameters or {})
                records = await result.data()
                return records
            except Exception as e:
                logger.error(f"Neo4j Query Error: {e}")
                raise e

    def verify_connectivity(self):
        try:
            # Sync driver just for health check
            driver = GraphDatabase.driver(self.uri, auth=(self.user, self.password))
            driver.verify_connectivity()
            return True
        except Exception:
            return False

# Singleton instance
_client_instance = None

def get_neo4j_client() -> Neo4jClient:
    global _client_instance
    if not _client_instance:
        _client_instance = Neo4jClient()
    return _client_instance
