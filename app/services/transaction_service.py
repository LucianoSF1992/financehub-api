from datetime import datetime, timezone
from uuid import uuid4

from app.domain.entities.transaction import Transaction
from app.repositories.transaction_repository import TransactionRepository
from app.schemas.transaction import TransactionCreate


class DuplicateTransactionError(Exception):
    pass


class TransactionService:

    def __init__(self, repository: TransactionRepository):
        self.repository = repository

    def create_transaction(
        self,
        data: TransactionCreate
    ) -> Transaction:

        existing = self.repository.get_by_external_id(
            external_id=data.external_id,
            source=data.source
        )

        if existing:
            raise DuplicateTransactionError(
                "Lançamento financeiro já recebido."
            )

        transaction = Transaction(
            id=uuid4(),
            external_id=data.external_id,
            source=data.source,
            description=data.description,
            amount=data.amount,
            currency=data.currency,
            occurred_at=data.occurred_at,
            received_at=datetime.now(timezone.utc),
            status="received"
        )

        self.repository.add(transaction)

        return transaction

    def list_transactions(self) -> list[Transaction]:
        return self.repository.list_all()