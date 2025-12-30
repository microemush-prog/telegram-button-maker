import pytest
import asyncio
import redis.asyncio as redis

@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(scope="session")
async def redis_client():
    client = redis.from_url("redis://localhost:6379/15")
    yield client
    await client.flushdb()
    await client.aclose()

@pytest.fixture
async def clean_redis(redis_client):
    await redis_client.flushdb()
    return redis_client