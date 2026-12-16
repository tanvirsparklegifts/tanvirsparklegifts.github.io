# ELITEAXIS GLOBAL — Gumroad Store Integration

## Commerce architecture

- Primary brand and discovery storefront: https://tanvirsparklegifts.github.io/store/
- Official Gumroad seller account: https://eliteaxisglobal.gumroad.com/
- Gumroad is the hosted product-page, checkout, payment-processing and digital-delivery layer.
- The ELITEAXIS GLOBAL website owns the brand presentation, product discovery, category navigation and product descriptions.
- Customer checkout and file delivery remain on Gumroad. The website must never claim that payment is completed on the ELITEAXIS domain.

## Website integration

The public storefront loads Gumroad's official overlay script once:
`https://gumroad.com/js/gumroad.js`

Product purchase links point to the creator's canonical Gumroad product URLs. The page uses custom ELITEAXIS-styled links, with the Gumroad product page as the fallback destination if the overlay cannot load.

Official Gumroad guidance:
- https://gumroad.com/help/article/44-build-gumroad-into-your-website
- https://gumroad.com/help/article/144-send-customers-directly-to-your-payment-form

## Current product catalogue

| Product | Gumroad permalink | Price | State |
|---|---|---:|---|
| Crypto Airdrop & Wallet Farming Tracker | cmlcim | $4.99 | Published |
| Professional Crypto Portfolio Tracker | pfgye | $6.99 | Published |
| Lightweight Binance & Bitget Crypto Telegram Signal Bot (Python) | lldwvb | $7.99 | Published |
| Crypto Risk & Position Size Calculator | dspjnw | $9.99 minimum | Unpublished pending file QA |
| Python FastAPI REST API Starter Kit | EA-API-001 | TBD | Preparing for release |

## Verified catalogue snapshot — 2026-12-16

The three published product names, USD prices, published flags and canonical URLs above were checked against the connected Gumroad seller catalogue on 2026-12-16. The website cards currently display the matching USD prices. Re-check Gumroad before any price or availability change; this document is a dated snapshot, not a live price feed.

## Sale notification and order automation design

Gumroad Ping is a notification trigger, not proof of payment. The future receiver must accept only the minimum event identifier, authenticate the configured endpoint with a high-entropy secret, fetch the sale independently from the Gumroad Sales API using a server-side token, and base order state only on the API response. Never trust buyer email, amount, product name, refund flags or license data from the incoming Ping body. Deduplicate provider events in the database and distinguish sale, refund and dispute event types. Do not grant an entitlement until the verified sale maps to an approved product and is not refunded, partially refunded or charged back. Refunds, disputes and entitlement revocation must be auditable; sensitive customer actions remain human-reviewed.

Keep all Gumroad tokens and webhook secrets in Render's secret environment settings. Do not add credentials to this repository, website JavaScript, public HTML or logs. A webhook endpoint must acknowledge promptly and process durable work asynchronously; add a reconciliation job against Gumroad sales to recover missed notifications. No webhook has been configured yet, and no order processing is currently live.

## Synchronization rules

- Never expose Gumroad credentials or API tokens in this public repository or browser JavaScript.
- Static product cards are a public catalogue mirror, not a live Gumroad API feed.
- When products are added, renamed, repriced, unpublished or removed in Gumroad, update this catalogue and verify the live site.
- Future automation must run server-side using protected credentials and should reconcile product state before publishing website changes.
- Do not publish a product as available until its downloadable files, licence, product claims and delivery workflow have been checked.

## Limitations

- Gumroad overlay opens Gumroad-hosted product content and checkout; final payment does not complete on the ELITEAXIS domain.
- The website currently does not own customer accounts, orders, payment webhooks or digital entitlements.
- Gumroad product content and file delivery remain controlled by Gumroad.
- A working overlay interaction still needs a real browser click-through test on the deployed page.
