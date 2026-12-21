from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.domain.entities.transaction import TransactionSource


class TransactionCreate(BaseModel):
    external_id: str = Field(min_length=1, max_length=100)

    source: TransactionSource

    description: str = Field(min_length=3, max_length=255)

    amount: Decimal = Field(
        gt=0,
        max_digits=15,
        decimal_places=2
    )

    currency: str = Field(
        default="BRL",
        pattern=r"^[A-Z]{3}$"
    )

    occurred_at: datetime


class TransactionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    external_id: str
    source: TransactionSource
    description: str
    amount: Decimal
    currency: str
    occurred_at: datetime
    received_at: datetime
    status: str