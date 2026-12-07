from src.repository.fund_repo import check_account_balance
from src.model.fund_model import TransferRequest

def check_balance(account_no : None):

    if account_no is None:
        raise ValueError("User not found")

    user_balance = check_account_balance(account_no)
    return user_balance

def transfer_fund(transferDetails : TransferRequest):

    if transferDetails.sender is None or transferDetails.receiver is None:
        raise ValueError("Please enter the valid details.")

    if transferDetails.amount is None or transferDetails.amount<=0:
        raise ValueError("Please enter valid amount.")

    if transferDetails.sender==transferDetails.receiver:
        raise ValueError("Sender and Receiver account can't be same.")

    