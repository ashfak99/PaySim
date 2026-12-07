from fastapi import APIRouter, Depends, HTTPException, status
from src.api.schemas.auth import LoginRequest, TokenResponse
from src.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
async def login(credentials: LoginRequest, service: AuthService = Depends()):
    token = await service.authenticate(credentials.username, credentials.password)
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return TokenResponse(access_token=token, token_type="bearer")


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(refresh_token: str, service: AuthService = Depends()):
    token = await service.refresh(refresh_token)
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return TokenResponse(access_token=token, token_type="bearer")