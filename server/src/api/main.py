from fastapi import APIRouter

from src.api.routes import funds, users

api_router = APIRouter()
api_router.include_router(users.router)
api_router.include_router(funds.router)