from fastapi import APIRouter, Depends, HTTPException, status
from src.api.schemas.user import UserCreate, UserResponse, UserUpdate
from src.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate, service: UserService = Depends()):
    return await service.create_user(user)


@router.get("/{account_no}", response_model=UserResponse)
async def get_user(account_no: str, service: UserService = Depends()):
    user = await service.get_user(account_no)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.patch("/{account_no}", response_model=UserResponse)
async def update_user(account_no: str, user_update: UserUpdate, service: UserService = Depends()):
    user = await service.update_user(account_no, user_update)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.delete("/{account_no}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(account_no: str, service: UserService = Depends()):
    deleted = await service.delete_user(account_no)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")