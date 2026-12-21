from abc import ABC, abstractmethod
from uuid import UUID

from app.domain.entities.transaction import Transaction, TransactionSource


class TransactionRepository(ABC):

    @abstractmethod
    def add(self, transaction: Transaction) -> None:
        pass

    @abstractmethod
    def get_by_external_id(
        self,
        external_id: str,
        source: TransactionSource
    ) -> Transaction | None:
        pass

    @abstractmethod
    def list_all(self) -> list[Transaction]:
        pass


class InMemoryTransactionRepository(TransactionRepository):

    def __init__(self):
        self._transactions: dict[UUID, Transaction] = {}

    def add(self, transaction: Transaction) -> None:
        self._transactions[transaction.id] = transaction

    def get_by_external_id(
        self,
        external_id: str,
        source: TransactionSource
    ) -> Transaction | None:

        for transaction in self._transactions.values():

            if (
                transaction.external_id == external_id
                and transaction.source == source
            ):
                return transaction

        return None

    def list_all(self) -> list[Transaction]:
        return list(self._transactions.values())