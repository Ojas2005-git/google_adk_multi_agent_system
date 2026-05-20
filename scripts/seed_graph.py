import asyncio
from graph.neo4j_client import get_neo4j_client

async def seed_data():
    client = get_neo4j_client()
    await client.connect()
    
    # Sample data mimicking an enterprise environment
    queries = [
        "MERGE (hr:Department {id: 'd1', name: 'Human Resources'})",
        "MERGE (eng:Department {id: 'd2', name: 'Engineering'})",
        "MERGE (e1:Employee {id: 'e1', name: 'Alice'})",
        "MERGE (e2:Employee {id: 'e2', name: 'Bob'})",
        "MERGE (p1:Project {id: 'p1', name: 'ADK Migration'})",
        "MERGE (a1:API {id: 'a1', name: 'Gemini Gateway'})",
        
        "MERGE (e1)-[:WORKS_IN]->(hr)",
        "MERGE (e2)-[:WORKS_IN]->(eng)",
        "MERGE (e2)-[:MANAGES]->(p1)",
        "MERGE (p1)-[:DEPENDS_ON]->(a1)"
    ]
    
    for query in queries:
        try:
            await client.run_query(query)
            print(f"Executed: {query}")
        except Exception as e:
            print(f"Error executing {query}: {e}")
            
    await client.close()
    print("Graph seeded successfully.")

if __name__ == "__main__":
    asyncio.run(seed_data())
