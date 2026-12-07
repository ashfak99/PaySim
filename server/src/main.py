from decimal import Decimal
from fastapi import FastAPI, HTTPException
from src.services.user_services import open_account, view_account, view_account_by_username, close_account
from src.services.fund_services import check_balance, transfer_fund
from src.model.user_model import User
from src.model.fund_model import TransferRequest
from src.database.init_db import init_db
from src.utils._id_generator import generate_account_number

app = FastAPI(title="PaySim")


@app.on_event("startup")
def startup():
    init_db()


@app.post("/accounts")
def create_account(name: str, email: str, username: str, phone: str):
    user = User(account_no=generate_account_number(), name=name, email=email, username=username, phone=phone)
    open_account(user)
    return {"account_no": user.account_no}


@app.get("/accounts/{account_no}")
def get_account(account_no: str):
    try:
        return {"detail": str(view_account(account=account_no))}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.get("/accounts/by-username/{username}")
def get_account_by_username(username:str):
    try:
        return {"detail" : str(view_account_by_username(username=username))}
    except ValueError as e:
        raise HTTPException(status_code=404,detail=str(e))


@app.delete("/accounts/{account_no}")
def delete_account(account_no: str):
    try:
        close_account(account_no=account_no)
        return {"message": "Account successfully closed."}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.get("/accounts/{account_no}/balance")
def get_balance(account_no: str):
    try:
        return {"detail": str(check_balance(account_no))}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.post("/transfers")
def create_transfer(sender: str, receiver: str, amount: Decimal):
    transfer = TransferRequest(sender, receiver, amount)
    try:
        completed_transfer = transfer_fund(transfer)
        return {
            "message": "Transfer completed",
            "transfer_id": completed_transfer.transfer_id,
            "sender": completed_transfer.sender,
            "receiver": completed_transfer.receiver,
            "amount": str(completed_transfer.amount),
            "created_at": completed_transfer.date,
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
