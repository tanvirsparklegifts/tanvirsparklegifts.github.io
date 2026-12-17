# ELITEAXIS GLOBAL — Gumroad Store Integration

## Commerce architecture

- Primary brand and discovery storefront: https://tanvirsparklegifts.github.io/store/
- Official Gumroad seller account: https://eliteaxisglobal.gumroad.com/
- Gumroad is the hosted product-page, checkout, payment-processing and digital-delivery layer.
- The ELITEAXIS GLOBAL website owns the brand presentation, product discovery, category navigation and product descriptions.
- Customer checkout and file delivery remain on Gumroad. The website must never claim that payment is completed on the ELITEAXIS domain.

## Website integration

**Pre-launch state:** the website currently has no external Gumroad product/checkout links and does not load the Gumroad overlay script. The marketplace section is informational only and states that checkout will open after all five divisions pass release review. This prevents accidental purchase attempts while products are being completed.

At the coordinated launch, add each approved product's canonical Gumroad URL and enable the official overlay script only after its buyer-delivery test succeeds. Keep a direct product-page fallback if the overlay cannot load.

Official Gumroad guidance:
- https://gumroad.com/help/article/44-build-gumroad-into-your-website
- https://gumroad.com/help/article/144-send-customers-directly-to-your-payment-form

## Current product catalogue

| Product | Gumroad permalink | Price | State |
|---|---|---:|---|
| Crypto Airdrop & Wallet Farming Tracker | cmlcim | $4.99 | Unpublished — pre-launch |
| Professional Crypto Portfolio Tracker | pfgye | $6.99 | Unpublished — pre-launch |
| Lightweight Binance & Bitget Crypto Telegram Signal Bot (Python) | lldwvb | $7.99 | Unpublished — pre-launch |
| Crypto Risk & Position Size Calculator | dspjnw | $9.99 minimum | Unpublished pending file QA |
| Python FastAPI REST API Starter Kit | EA-API-001 | TBD | Preparing for release |

## Verified catalogue snapshot — 2026-12-16

The three product names, USD prices and canonical URLs were checked against the connected Gumroad seller catalogue on 2026-12-16. All three legacy listings were subsequently unpublished to honour the coordinated pre-launch plan. Re-check Gumroad before any price or availability change; this document is a dated snapshot, not a live price feed.

## Sale notification and order automation design

Gumroad Ping is a notification trigger, not proof of payment. **Signing is optional and is not enabled by default.** Before enabling an endpoint, configure a long, unguessable URL token and keep it private. If Ping signing is enabled in Gumroad Settings, verify the `t` and `v1` values from the `X-Gumroad-Signature` header using HMAC-SHA256 over `timestamp + "." + exact raw request body`, constant-time comparison and a five-minute timestamp window. Do not re-encode the parsed form body before signature verification. If signing is not enabled, do not expect that header; the URL token is only a transport gate, not proof that the payload is genuine. Resource-subscription notifications are a separate mechanism and are not signed with the Ping signing secret; authenticate them with their registered per-subscription URL token.

Gumroad delivers notifications at least once and event order is not guaranteed. Deduplicate by `(sale_id, resource_name)`—not by sale ID alone—and model `sale`, `refund`, `dispute` and `dispute_won` as separate event types. Respond with 2xx within five seconds, then process asynchronously. Gumroad retries only selected 499/5xx responses on a short schedule and stops after its retry window, so run periodic reconciliation. Treat every notification as an untrusted trigger: fetch the sale independently with `GET https://api.gumroad.com/v2/sales/:id` using a server-side token with the `view_sales` scope and base order state on the API response. Never trust buyer email, amount, product name, refund flags or licence data from the incoming notification body. Do not grant an entitlement until the verified sale maps to an approved product and is not refunded, charged back or disputed. Refunds, disputes and entitlement revocation must be auditable; sensitive customer actions remain human-reviewed.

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


## Coordinated launch pause — 2026-12-16

The three existing Gumroad products (`cmlcim`, `pfgye`, `lldwvb`) were verified unpublished on 2026-12-17. External Gumroad shop/product links and the overlay script are disabled on the website during pre-launch. Do not republish any listing or enable checkout until all five divisions are complete, every offered product passes its package/licence/delivery QA, the website release review passes, and the coordinated launch is explicitly approved.
