from redis import asyncio as aioredis
from fastapi import FastAPI
from pydantic import BaseModel


class MyModel(BaseModel):
    field: str


app = FastAPI(title="Python FastAPI Hackathon")
redis = aioredis.from_url("redis://localhost:6379", decode_responses=True)


@app.get("/health/")
async def health_check():
    health_check_count = await redis.incr("health_checks")
    return {"Healthy": True, "NumChecks": health_check_count}


@app.post("/foo/", response_model=MyModel)
async def foo(bar: MyModel):
    # Example
    return bar


@app.on_event("startup")
async def populate_cache():
    await redis.flushall()
    # await redis.set(get_key("predictions", "NINJA"), "TURTLES")
