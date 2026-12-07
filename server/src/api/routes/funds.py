from fastapi import APIRouter, Depends, HTTPException, status
from src.api.schemas.fund import FundResponse, TransferCreate, TransferResponse, BalanceResponse
from src.services.fund_service import FundService

router = APIRouter(prefix="/funds", tags=["funds"])


@router.get("/{account_no}/balance", response_model=BalanceResponse)
async def get_balance(account_no: str, service: FundService = Depends()):
    balance = await service.get_balance(account_no)
    if balance is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")
    return BalanceResponse(account_no=account_no, balance=balance)


@router.post("/transfer", response_model=TransferResponse, status_code=status.HTTP_201_CREATED)
async def create_transfer(transfer: TransferCreate, service: FundService = Depends()):
    try:
        return await service.create_transfer(transfer)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/{account_no}/transfers", response_model=list[TransferResponse])
async def get_transfers(account_no: str, limit: int = 50, offset: int = 0, service: FundService = Depends()):
    return await service.get_transfers(account_no, limit, offset)