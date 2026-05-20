import os
import redis.asyncio as redis
from typing import Optional

redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")

# Global pool
redis_pool: Optional[redis.ConnectionPool] = None

async def get_redis() -> redis.Redis:
    global redis_pool
    if not redis_pool:
        redis_pool = redis.ConnectionPool.from_url(redis_url, decode_responses=True)
    return redis.Redis(connection_pool=redis_pool)

async def check_rate_limit(key: str, limit: int = 10, window: int = 60) -> bool:
    """
    Simple token bucket / window rate limiting using Redis.
    """
    client = await get_redis()
    current = await client.get(key)
    
    if current and int(current) >= limit:
        return False
        
    pipe = client.pipeline()
    pipe.incr(key, 1)
    if not current:
        pipe.expire(key, window)
    await pipe.execute()
    return True

async def save_checkpoint(session_id: str, state: dict):
    """
    Save the agent workflow state for resuming.
    """
    import json
    client = await get_redis()
    await client.set(f"checkpoint:{session_id}", json.dumps(state), ex=86400) # 24 hr expiry

async def load_checkpoint(session_id: str) -> Optional[dict]:
    import json
    client = await get_redis()
    data = await client.get(f"checkpoint:{session_id}")
    if data:
        return json.loads(data)
    return None
