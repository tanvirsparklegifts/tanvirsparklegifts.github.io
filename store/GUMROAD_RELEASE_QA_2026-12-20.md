# EliteAxis Gumroad Release QA — 2026-12-20

## Scope and method
Read-only inspection of the connected Gumroad creator account, the three existing product listings and their attachment manifests, plus the matching public GitHub product-kit directories. Offline smoke tests were run against the public-repository EA-TRD-001 Python source. No product was published, no checkout was enabled, no test purchase was made, and no funds or customer data were touched.

## Account and listing state
- Creator profile: ELITEAXIS GLOBAL (@eliteaxisglobal).
- Email confirmed; account reports publishing permission available and no missing setup items.
- Three products found; all three are unpublished drafts.
- Gumroad product file manifests:
  - Crypto Airdrop & Wallet Farming Tracker: one `crypto_airdrop_tracker.xlsx` attachment (6,612 bytes).
  - Professional Crypto Portfolio Tracker: one `crypto_portfolio_tracker.xlsx` attachment (5,996 bytes).
  - Lightweight Binance & Bitget Telegram Market Alert Bot: eight attachments, including legacy files and multiple v2.0 source/setup guide files.

## Findings — release blockers
1. **Workbook binary validation blocked.** Gumroad exposes attachment names, types and sizes through the connected listing tools, but not the actual binary contents. The public GitHub kits currently contain CSV + README only for EA-WEB3-001 and EA-FIN-001; no matching XLSX binaries are present in the inspected repository tree. Therefore workbook formulas, sheet names, formatting, Excel compatibility and file-open integrity have NOT been verified.
2. **Portfolio workbook parity is unproven.** Gumroad description says the buyer receives an XLSX workbook; GitHub source package is currently a CSV starter and formula reference. Need compare and reconcile the actual XLSX with the documented formulas before release.
3. **Telegram Bot attachment ambiguity.** The Gumroad product has eight attachments: legacy `requirements`, `README`, `bot` plus multiple v2.0 setup/source attachments. The listing itself warns buyers to ignore earlier similarly titled draft attachments. This is a buyer-confusion risk. The available Gumroad connector has no attachment-delete operation, so cleanup requires the product editor or a replacement clean draft listing.
4. **Version/source mismatch.** The public GitHub EA-TRD-001 kit is labelled v1.0 draft and its source uses Binance's public ticker endpoint only. Its README explicitly says Bitget adapter is not implemented. Gumroad listing describes v2.0 Binance + Bitget using CCXT. The public repo source and Gumroad delivery must be reconciled; they are not currently proven to be the same release.
5. **No end-to-end buyer delivery test.** Products are unpublished, so checkout and post-purchase download delivery cannot be exercised without changing publication state or using an authorized test workflow. This remains pending.

## Offline code tests
The public-repository EA-TRD-001 source passed five offline unit tests covering:
- public ticker response parsing and request URL construction (mocked response);
- dry-run alert does not make a network request;
- live Telegram send refuses to run without credentials;
- Telegram success response accepted;
- Telegram API failure response raises an error.

These tests do not prove live Binance availability, live Telegram delivery, Bitget support, uptime, or trading performance. The bot is read-only and does not place orders.

## Data-template checks
- Portfolio CSV: 9 columns; documented cost basis, valuation, P&L and zero-cost return formulas are arithmetically consistent in a sample calculation.
- Airdrop CSV: 12 columns; sample row and required headers parse successfully.
- These checks apply to the public CSV templates, not to the Gumroad XLSX attachments.

## Release decision
**NOT RELEASE READY — QA BLOCKED.** Keep all three Gumroad products unpublished. Do not activate checkout.

## Required remediation
1. Obtain the actual Gumroad XLSX files or export the exact attachments for binary/formula testing; reconcile them with GitHub source packages.
2. Replace the airdrop/portfolio listing attachments only after verifying the workbook binaries and ensuring their versions match the repository release.
3. Clean the Telegram Bot delivery down to one unambiguous, tested source + requirements + setup guide set; confirm whether the Gumroad v2.0 code supports both exchanges.
4. Align the GitHub product kit with the actual Gumroad release version and add a repeatable test suite for the released source.
5. Perform a controlled buyer-download test only through an authorized Gumroad test mechanism, without publishing to the public storefront.

## Follow-up verification — 2026-12-20
- GitHub Actions `Website QA` for commit `6628422a14e044c0841a42166d0f9fae39bd7ad5` completed with conclusion `success` (push event).
- Re-fetched all three Gumroad product records and attachment manifests. All three remain unpublished; prices remain $4.99, $6.99 and $7.99 respectively; each listing still reports zero sales.
- Airdrop and portfolio product descriptions each promise one XLSX attachment; manifests confirm the expected filenames and byte sizes, but the connector still does not expose file bytes. Binary QA remains blocked.
- Telegram manifest confirms three legacy attachments and five v2.0-labelled attachments. There are two setup guides and two source files labelled v2.0; the listing's own instruction to ignore earlier files remains a material buyer-delivery defect.
- The Gumroad connector exposes no attachment download or delete action. No safe in-place cleanup or binary inspection can be completed through this connection.


## Remediation actions — companion files attached
- Added `EA-AIRDROP-TRACKER-v1.0.0.csv` and `EA-AIRDROP-TRACKER-START-HERE-v1.0.0.txt` to the unpublished Airdrop Tracker draft through Gumroad's connected file-attachment action.
- Added `EA-PORTFOLIO-TRACKER-v1.0.0.csv` and `EA-PORTFOLIO-TRACKER-START-HERE-v1.0.0.txt` to the unpublished Portfolio Tracker draft.
- Re-fetched both manifests and verified all four new companion files are attached. Original XLSX attachments remain present; their binary contents are still not accessible through the connector and have not been replaced or certified.
- The portfolio CSV contains the 10-column template and row-2 formulas for cost basis, market value, unrealized P&L and return. The airdrop CSV contains the 12-column task/reward tracker header and a starter row. Both guides include use instructions and security warnings.
- Both products remain unpublished; their prices and checkout state were not changed. These companion CSVs are additive remediation, not proof that the existing XLSX binaries are correct.

## Safety and publication guardrail
All three Gumroad products remained unpublished throughout this QA pass. No publish, price change, cover change, file replacement or checkout action was performed.
