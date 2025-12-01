from fastapi import FastAPI
from app.projects.routes import router as project_router
from app.jwt.auth_routes import router as auth_router
from app.dbx import Base, engine
from app.redis_client import redis_client

app = FastAPI(title="Project Automation Tools")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # check redis connection
    pong = await redis_client.ping()
    print("Redis connected", pong)

app.include_router(auth_router)
app.include_router(project_router)
