from fastapi import APIRouter, HTTPException, status

from app.repositories.transaction_repository import (
    InMemoryTransactionRepository
)
from app.schemas.transaction import TransactionCreate, TransactionResponse
from app.services.transaction_service import (
    TransactionService,
    DuplicateTransactionError
)


router = APIRouter(
    prefix="/api/v1/transactions",
    tags=["Transactions"]
)

repository = InMemoryTransactionRepository()
service = TransactionService(repository)


@router.post(
    "",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED
)
def create_transaction(data: TransactionCreate):

    try:
        return service.create_transaction(data)

    except DuplicateTransactionError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        ) from error


@router.get("", response_model=list[TransactionResponse])
def list_transactions():

    return service.list_transactions()