from fastapi import FastAPI

from app.api.routes import health, transactions


app = FastAPI(
    title="FinanceHub API",
    description="API de integração e processamento financeiro.",
    version="1.0.0",
)


@app.get("/")
def root():

    return {
        "application": "FinanceHub",
        "message": "FinanceHub API está funcionando!"
    }


app.include_router(health.router)
app.include_router(transactions.router)