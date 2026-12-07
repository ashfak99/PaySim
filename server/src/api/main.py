from fastapi import APIRouter
from src.api.routes import users, funds, auth

api_router = APIRouter()

api_router.include_router(users.router)
api_router.include_router(funds.router)
api_router.include_router(auth.router)