# Store database migrations

Run from `store-api/` with the Neon `DATABASE_URL` configured privately:

```bash
alembic revision --autogenerate -m "describe change"
alembic upgrade head
```

Review every generated migration before applying it to the Neon database. Never run migrations against AETHERON or BLACK LOTUS databases.
