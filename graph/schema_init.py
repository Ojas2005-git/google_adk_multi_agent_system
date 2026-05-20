import asyncio
from graph.neo4j_client import get_neo4j_client

async def init_schema():
    client = get_neo4j_client()
    await client.connect()
    
    queries = [
        "CREATE CONSTRAINT IF NOT EXISTS FOR (e:Employee) REQUIRE e.id IS UNIQUE",
        "CREATE CONSTRAINT IF NOT EXISTS FOR (d:Department) REQUIRE d.id IS UNIQUE",
        "CREATE CONSTRAINT IF NOT EXISTS FOR (p:Project) REQUIRE p.id IS UNIQUE",
        "CREATE CONSTRAINT IF NOT EXISTS FOR (a:API) REQUIRE a.id IS UNIQUE",
        "CREATE CONSTRAINT IF NOT EXISTS FOR (t:Tool) REQUIRE t.id IS UNIQUE",
        "CREATE INDEX IF NOT EXISTS FOR (e:Employee) ON (e.name)"
    ]
    
    for query in queries:
        try:
            await client.run_query(query)
            print(f"Executed: {query}")
        except Exception as e:
            print(f"Error executing {query}: {e}")
    
    await client.close()

if __name__ == "__main__":
    asyncio.run(init_schema())
