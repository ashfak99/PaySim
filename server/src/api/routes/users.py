from fastapi import APIRouter, HTTPException

from src.model.user_model import User
from src.services.user_services import (
    close_account,
    open_account,
    view_account,
    view_account_by_username,
)
from src.utils._id_generator import generate_account_number


router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.post("")
def create_account(name: str, email: str, username: str, phone: str):
    user = User(
        account_no=generate_account_number(),
        name=name,
        email=email,
        username=username,
        phone=phone,
    )
    try:
        open_account(user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"account_no": user.account_no}


@router.get("/by-username/{username}")
def get_account_by_username(username: str):
    try:
        return {"detail": str(view_account_by_username(username=username))}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/{account_no}")
def get_account(account_no: str):
    try:
        return {"detail": str(view_account(account=account_no))}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{account_no}")
def delete_account(account_no: str):
    try:
        close_account(account_no=account_no)
        return {"message": "Account successfully closed."}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
