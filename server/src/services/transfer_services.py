from src.repository.transfer_repo import get_transaction_history

def transaction_history_by_aacount_no(account_no:str):
    return get_transaction_history(account_id=account_no)