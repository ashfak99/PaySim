from decimal import Decimal, InvalidOperation

from src.repository.fund_repo import check_account_balance, check_account_balance_through_username
from src.repository.fund_repo import transfer_funds, transfer_fund_through_username
from src.model.fund_model import TransferRequest


def check_balance(account_no: str):

    if account_no is None:
        raise ValueError("User not found")

    user_balance = check_account_balance(account_no)
    return user_balance

def transfer_fund(transfer_details: TransferRequest):

    if not transfer_details.sender or not transfer_details.receiver:
        raise ValueError("Please enter the valid details.")

    if transfer_details.sender == transfer_details.receiver:
        raise ValueError("Sender and receiver accounts can't be the same.")

    try:
        amount = Decimal(str(transfer_details.amount))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError("Please enter a valid amount.")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Please enter valid amount.")

    try:
        normalized_amount = amount.quantize(Decimal("0.01"))
    except InvalidOperation:
        raise ValueError("Transfer amount is outside the supported range.")

    if normalized_amount != amount or normalized_amount > Decimal("9999999999.99"):
        raise ValueError("Transfer amount must be up to 10 digits with at most 2 decimal places.")

    return transfer_funds(
        sender_account=transfer_details.sender,
        receiver_account=transfer_details.receiver,
        amount=normalized_amount,
    )

def transfer_fund_through_username_service(transfer_details: TransferRequest):

    if not transfer_details.sender or not transfer_details.receiver:
        raise ValueError("Please enter the valid details.")

    if transfer_details.sender == transfer_details.receiver:
        raise ValueError("Sender or receiver account not be same.")

    return transfer_fund_through_username(
        sender_username=transfer_details.sender,
        receiver_username=transfer_details.receiver,
        amount=transfer_details.amount
    )

def check_balance_by_username_service(username: str):
    user_balance = check_account_balance_through_username(username=username)
    return user_balance