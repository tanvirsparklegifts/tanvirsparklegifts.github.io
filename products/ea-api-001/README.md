# EA Digital — FastAPI REST API Starter Kit

Product code: EA-API-001  
Preview version: 0.1.0  
Status: Development preview — not approved for sale.

## Included
- FastAPI application factory and versioned API route structure
- Health and readiness endpoints
- Pydantic Settings and environment configuration
- Validated example request/response endpoint
- Pytest and FastAPI TestClient tests
- Dockerfile and local development instructions

## Requirements
Python 3.12+, pip. Docker is optional.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
uvicorn app.main:app --reload
```
On Windows activate with .venv\\Scripts\\activate.

Open http://127.0.0.1:8000/health and http://127.0.0.1:8000/docs.

## Tests
```bash
pytest -q
```

## Docker
```bash
docker build -t ea-fastapi-starter .
docker run --rm -p 8000:8000 ea-fastapi-starter
```

## Configuration
Copy .env.example to .env. Never commit real credentials. Keep production secrets in your hosting provider's secret manager.

## Project layout
app/core contains settings; app/api/routes contains health and example routes; tests contains automated checks.

## Production hardening
This is a foundation, not a security certification. Before production use, add suitable authentication/authorization, rate limiting, request-size limits, database migrations, backups, monitoring, TLS, secret rotation, dependency scanning and privacy/legal review.

## Licence and release
The preview has no final commercial licence yet. Do not redistribute or use commercially until ELITEAXIS GLOBAL approves the final licence and release package.

## Changelog
0.1.0-preview: initial starter structure, configuration, example routes, tests and container setup.
