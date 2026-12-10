from fastapi import APIRouter, HTTPException
from src.services.transfer_services import transaction_history_by_aacount_no

router = APIRouter(prefix="/transfers", tags=["transfers"])

@router.get("{account_no}/history")
def transaction_history_account_no(account_no: str):
    try:
        return transaction_history_by_aacount_no(account_no)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))