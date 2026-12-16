# ELITEAXIS GLOBAL Store API

Private-data-free application source for the ELITEAXIS GLOBAL digital commerce backend. This service is isolated under `store-api/`; it does not share AETHERON, BLACK LOTUS, or any other project database.

## Current phase

Phase 2 — backend foundation and protected product administration:
- FastAPI application and Neon PostgreSQL connection
- Catalogue endpoint exposes active products only
- Admin product listing, draft creation and controlled product updates
- Admin routes require a server-side `ADMIN_API_KEY` bearer credential
- New products are forced to draft status; publishing is a separate deliberate QA decision
- CI tests cover health, readiness, catalogue bounds and admin access guards

Not implemented: customer authentication, cart/order creation, payment capture, provider webhooks, protected downloads, refunds or live payment processing. Do not advertise the store as transactional until these are implemented and end-to-end tested.

## Local setup

1. Use Python 3.12 or newer.
2. Create a virtual environment and install requirements.
3. Copy `.env.example` to `.env`.
4. Set `DATABASE_URL` and a strong random `ADMIN_API_KEY` privately.
5. Run `uvicorn app.main:app --reload`.

Never commit secrets or paste them into chat. Configure secrets in the hosting provider's environment settings.

## Endpoints

- `GET /` — service identity
- `GET /health` — process health
- `GET /ready` — database connectivity check
- `GET /api/v1/catalog` — public active catalogue
- `GET /api/v1/admin/products` — protected admin product list
- `POST /api/v1/admin/products` — protected draft product creation
- `PATCH /api/v1/admin/products/{id}` — protected product updates

Admin requests require `Authorization: Bearer <ADMIN_API_KEY>`. If the key is not configured, admin routes fail closed with HTTP 503. Invalid credentials receive HTTP 401. Do not place the key in public frontend code, browser storage, or Git.

## Product publishing policy

Create products as drafts. Complete package QA, documentation, licensing/IP checks, pricing and fulfilment readiness before changing status to `active`. Only active products appear in the public catalogue.

## Security gates before public commerce

- Add customer authentication, authorization, email verification and rate limits.
- Add order state machine, immutable price snapshots and idempotency.
- Integrate a compliant payment provider in sandbox mode first.
- Verify webhook signatures, replay protection and event idempotency.
- Implement expiring download links and entitlement checks.
- Verify payout eligibility, refunds, reconciliation, backups and restore.
- Complete mobile/browser and end-to-end QA.
