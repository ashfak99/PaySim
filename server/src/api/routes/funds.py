from decimal import Decimal

from fastapi import APIRouter, HTTPException

from src.model.fund_model import TransferRequest
from src.services.fund_services import check_balance, transfer_fund, transfer_fund_through_username_service, check_balance_by_username_service


router = APIRouter(tags=["funds"])


@router.get("/accounts/{account_no}/balance")
def get_balance(account_no: str):
    try:
        return {"detail": str(check_balance(account_no))}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/users/{username}/balance")
def get_balance_by_username(username: str):
    try:
        return {"detail" : str(check_balance_by_username_service(username))}
    except ValueError as e:
        raise HTTPException(status_code=404,detail=str(e))


@router.post("/transfers")
def create_transfer(sender: str, receiver: str, amount: Decimal):
    try:
        completed_transfer = transfer_fund(TransferRequest(sender, receiver, amount))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {
        "message": "Transfer completed",
        "transfer_id": completed_transfer.transfer_id,
        "sender": completed_transfer.sender,
        "receiver": completed_transfer.receiver,
        "amount": str(completed_transfer.amount),
        "created_at": completed_transfer.date,
    }

@router.post("/transfers_by_username")
def create_transfer_by_username(sender: str, receiver: str, amount: Decimal):
    try:
        completed_transfer = transfer_fund_through_username_service(TransferRequest(sender,receiver,amount))
    except ValueError as e:
        raise HTTPException(status_code=400,detail=str(e))

    return {
        "message": "Transfer completed",
        "transfer_id": completed_transfer.transfer_id,
        "sender": completed_transfer.sender,
        "receiver": completed_transfer.receiver,
        "amount": str(completed_transfer.amount),
        "created_at": completed_transfer.date,
    }