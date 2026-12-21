from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from enum import Enum
from uuid import UUID


class TransactionSource(str, Enum):
    ECOMMERCE = "ecommerce"
    BANK = "bank"
    BILLING = "billing"


@dataclass(frozen=True)
class Transaction:
    id: UUID
    external_id: str
    source: TransactionSource
    description: str
    amount: Decimal
    currency: str
    occurred_at: datetime
    received_at: datetime
    status: str = "received"