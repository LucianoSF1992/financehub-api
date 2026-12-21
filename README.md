# FinanceHub API

**Hub de Integração Financeira \| Financial Integration Hub**

[Português](#português) \| [English](#english)

------------------------------------------------------------------------

# Português

## Sobre o projeto

O FinanceHub é um projeto backend desenvolvido com Python e FastAPI,
cujo objetivo é simular uma plataforma de integração financeira capaz de
receber, validar, processar e consolidar lançamentos financeiros
provenientes de diferentes sistemas.

A solução está sendo desenvolvida com foco em rastreabilidade,
confiabilidade, escalabilidade e integração com sistemas ERP.

O projeto busca reproduzir desafios encontrados em ambientes
corporativos de modernização financeira.

## Tecnologias utilizadas

-   Python 3.13
-   FastAPI
-   Pydantic
-   Uvicorn
-   Docker
-   Oracle Database (planejado)
-   Amazon SQS e DLQ (planejado)
-   Pytest (planejado)

## Funcionalidades implementadas

-   API REST para recebimento de lançamentos financeiros.
-   Validação dos dados de entrada.
-   Identificação e bloqueio de lançamentos duplicados.
-   Consulta de lançamentos financeiros.
-   Endpoint de monitoramento da aplicação (Health Check).
-   Documentação automática com Swagger.
-   Arquitetura em camadas, separando domínio, serviços, repositórios e
    API.

## Endpoints disponíveis

  Método   Endpoint                 Descrição
  -------- ------------------------ -----------------------------------
  GET      `/`                      Informações da aplicação
  GET      `/health`                Verificação de saúde da API
  POST     `/api/v1/transactions`   Cadastro de lançamento financeiro
  GET      `/api/v1/transactions`   Consulta de lançamentos

## Arquitetura do projeto

``` text
FinanceHub/
├── app/
│   ├── api/
│   │   └── routes/
│   ├── core/
│   ├── domain/
│   │   └── entities/
│   ├── infrastructure/
│   │   ├── aws/
│   │   ├── database/
│   │   └── messaging/
│   ├── repositories/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── workers/
├── tests/
├── docs/
├── docker/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Como executar localmente

### 1. Clonar o repositório

``` bash
git clone https://github.com/LucianoSF1992/financehub-api.git
cd financehub-api
```

### 2. Criar o ambiente virtual

``` bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

Windows PowerShell:

``` powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

``` bash
python -m pip install -r requirements.txt
```

### 5. Executar a aplicação

``` bash
python -m uvicorn app.main:app --reload
```

### 6. Acessar a documentação da API

Swagger: http://127.0.0.1:8000/docs

Health Check: http://127.0.0.1:8000/health

## Exemplo de requisição

**POST /api/v1/transactions**

``` json
{
  "external_id": "PEDIDO-1001",
  "source": "ecommerce",
  "description": "Venda de produto",
  "amount": 159.90,
  "currency": "BRL",
  "occurred_at": "2026-12-21T14:30:00Z"
}
```

## Próximas implementações

-   [ ] Testes automatizados com Pytest.
-   [ ] Persistência de dados com Oracle Database.
-   [ ] Integração com Amazon SQS.
-   [ ] Implementação de Dead Letter Queue (DLQ).
-   [ ] Processamento assíncrono com Workers.
-   [ ] Implementação de idempotência persistente.
-   [ ] Integração simulada com ERP.
-   [ ] Containerização com Docker.
-   [ ] Pipeline CI/CD com GitHub Actions.
-   [ ] Monitoramento e rastreabilidade.

## Objetivo

Projeto desenvolvido para estudo e demonstração prática de
desenvolvimento backend, arquitetura de software, integração de sistemas
e serviços em nuvem.

------------------------------------------------------------------------

# English

## About the project

FinanceHub is a backend project built with Python and FastAPI. Its
purpose is to simulate a financial integration platform capable of
receiving, validating, processing, and consolidating financial
transactions from different systems.

The solution is being developed with a focus on traceability,
reliability, scalability, and ERP system integration.

The project aims to reproduce real-world challenges commonly found in
enterprise financial modernization initiatives.

## Technologies

-   Python 3.13
-   FastAPI
-   Pydantic
-   Uvicorn
-   Docker
-   Oracle Database (planned)
-   Amazon SQS and DLQ (planned)
-   Pytest (planned)

## Implemented features

-   REST API for receiving financial transactions.
-   Input data validation.
-   Duplicate transaction detection.
-   Financial transaction listing.
-   Application health check endpoint.
-   Automatic API documentation with Swagger.
-   Layered architecture separating domain, services, repositories, and
    API.

## Available endpoints

  Method   Endpoint                 Description
  -------- ------------------------ --------------------------------
  GET      `/`                      Application information
  GET      `/health`                API health check
  POST     `/api/v1/transactions`   Create a financial transaction
  GET      `/api/v1/transactions`   List financial transactions

## Project architecture

``` text
FinanceHub/
├── app/
│   ├── api/
│   │   └── routes/
│   ├── core/
│   ├── domain/
│   │   └── entities/
│   ├── infrastructure/
│   │   ├── aws/
│   │   ├── database/
│   │   └── messaging/
│   ├── repositories/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── workers/
├── tests/
├── docs/
├── docker/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Running locally

### 1. Clone the repository

``` bash
git clone https://github.com/LucianoSF1992/financehub-api.git
cd financehub-api
```

### 2. Create a virtual environment

``` bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

``` powershell
.\\.venv\\Scripts\\Activate.ps1
```

### 4. Install dependencies

``` bash
python -m pip install -r requirements.txt
```

### 5. Run the application

``` bash
python -m uvicorn app.main:app --reload
```

### 6. Access API documentation

Swagger: http://127.0.0.1:8000/docs

Health Check: http://127.0.0.1:8000/health

## Request example

**POST /api/v1/transactions**

``` json
{
  "external_id": "ORDER-1001",
  "source": "ecommerce",
  "description": "Product sale",
  "amount": 159.90,
  "currency": "BRL",
  "occurred_at": "2026-12-21T14:30:00Z"
}
```

## Upcoming features

-   [ ] Automated testing with Pytest.
-   [ ] Oracle Database persistence.
-   [ ] Amazon SQS integration.
-   [ ] Dead Letter Queue (DLQ) implementation.
-   [ ] Asynchronous processing with Workers.
-   [ ] Persistent idempotency implementation.
-   [ ] ERP integration simulation.
-   [ ] Docker containerization.
-   [ ] CI/CD pipeline with GitHub Actions.
-   [ ] Monitoring and traceability.

## Project goal

This project was created to demonstrate practical backend development,
software architecture, system integration, and cloud computing skills.

------------------------------------------------------------------------

**Author:** Luciano Ferreira

**GitHub:** [LucianoSF1992](https://github.com/LucianoSF1992)
