
from datetime import datetime, timezone
from decimal import Decimal

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.api.routes import transactions
from app.repositories.transaction_repository import (
    InMemoryTransactionRepository,
)
from app.services.transaction_service import TransactionService


@pytest.fixture
def client(monkeypatch):
    repository = InMemoryTransactionRepository()
    service = TransactionService(repository)

    # Isola o repositório em cada teste
    monkeypatch.setattr(transactions, "repository", repository)
    monkeypatch.setattr(transactions, "service", service)

    return TestClient(app)


@pytest.fixture
def valid_transaction():
    return {
        "external_id": "FIN-001",
        "source": "ecommerce",
        "description": "Compra realizada",
        "amount": "150.90",
        "currency": "BRL",
        "occurred_at": "2026-12-26T10:00:00Z",
    }


def test_create_transaction_success(client, valid_transaction):
    response = client.post(
        "/api/v1/transactions",
        json=valid_transaction,
    )

    assert response.status_code == 201

    data = response.json()

    assert data["external_id"] == "FIN-001"
    assert data["source"] == "ecommerce"
    assert data["description"] == "Compra realizada"
    assert Decimal(data["amount"]) == Decimal("150.90")
    assert data["currency"] == "BRL"
    assert data["status"] == "received"
    assert data["id"] is not None
    assert data["received_at"] is not None


def test_list_transactions(client, valid_transaction):
    client.post(
        "/api/v1/transactions",
        json=valid_transaction,
    )

    response = client.get("/api/v1/transactions")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["external_id"] == "FIN-001"


def test_duplicate_transaction_returns_conflict(
    client,
    valid_transaction,
):
    first_response = client.post(
        "/api/v1/transactions",
        json=valid_transaction,
    )

    second_response = client.post(
        "/api/v1/transactions",
        json=valid_transaction,
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409
    assert "detail" in second_response.json()


def test_same_external_id_with_different_source_is_allowed(
    client,
    valid_transaction,
):
    first_response = client.post(
        "/api/v1/transactions",
        json=valid_transaction,
    )

    second_transaction = valid_transaction.copy()
    second_transaction["source"] = "bank"

    second_response = client.post(
        "/api/v1/transactions",
        json=second_transaction,
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 201


def test_negative_amount_returns_validation_error(
    client,
    valid_transaction,
):
    invalid_transaction = valid_transaction.copy()
    invalid_transaction["amount"] = "-50.00"

    response = client.post(
        "/api/v1/transactions",
        json=invalid_transaction,
    )

    assert response.status_code == 422


def test_invalid_source_returns_validation_error(
    client,
    valid_transaction,
):
    invalid_transaction = valid_transaction.copy()
    invalid_transaction["source"] = "unknown"

    response = client.post(
        "/api/v1/transactions",
        json=invalid_transaction,
    )

    assert response.status_code == 422


def test_empty_external_id_returns_validation_error(
    client,
    valid_transaction,
):
    invalid_transaction = valid_transaction.copy()
    invalid_transaction["external_id"] = ""

    response = client.post(
        "/api/v1/transactions",
        json=invalid_transaction,
    )

    assert response.status_code == 422
