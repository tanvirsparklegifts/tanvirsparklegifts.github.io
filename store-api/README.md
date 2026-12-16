# ELITEAXIS GLOBAL Store API

Private-data-free application source for the ELITEAXIS GLOBAL digital commerce backend. This service is intentionally isolated under `store-api/`; it does not share AETHERON, BLACK LOTUS, or the Visa/CyberSource sandbox database.

## Current phase

Phase 1 — backend foundation:
- FastAPI application and configuration
- Neon PostgreSQL connection support
- SQLAlchemy data models for catalogue, customers, orders, payment events and digital entitlements
- Health and database-readiness endpoints

Not implemented yet: checkout, payment capture, webhook handlers, customer authentication, admin authentication, protected downloads, refunds, or live payment processing. Do not advertise the store as transactional until these are implemented and tested.

## Local setup

1. Use Python 3.11 or newer.
2. Create a virtual environment and install requirements.
3. Copy `.env.example` to `.env`.
4. Set `DATABASE_URL` to the Neon connection string privately. Never commit it.
5. Run the API with `uvicorn app.main:app --reload`.

```bash
cd store-api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Windows activation: `.venv\\Scripts\\activate`.

## Endpoints

- `GET /` — service identity
- `GET /health` — process health
- `GET /ready` — database connectivity check

## Database

The application uses PostgreSQL through SQLAlchemy. Schema creation is migration-driven; the API deliberately does not create or mutate tables automatically on startup. Alembic migrations will be added before the first database schema rollout.

## Deployment

Deploy as a separate web service with the repository root directory set to `store-api`. Configure `DATABASE_URL` and `APP_ENV=production` in the hosting provider's secret/environment settings. Do not put secrets in GitHub files, source code, or chat messages.

## Security gates before public commerce

- Add migration-reviewed schema and indexes.
- Add admin/customer authentication and authorization.
- Add CSRF/origin protections where applicable, rate limits and audit logs.
- Integrate a compliant payment provider in sandbox mode.
- Verify webhook signatures, replay protection and idempotency.
- Implement order state transitions and reconciliation.
- Use short-lived signed download links and entitlement checks.
- Test backups, restore, refunds, failure paths and production configuration.
