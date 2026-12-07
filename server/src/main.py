from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.api.main import api_router
from src.database.init_db import init_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(title="PaySim", lifespan=lifespan)
app.include_router(api_router)
