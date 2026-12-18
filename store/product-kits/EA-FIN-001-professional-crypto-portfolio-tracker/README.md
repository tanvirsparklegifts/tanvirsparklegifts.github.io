# EA-FIN-001 — Professional Crypto Portfolio Tracker
**EA DIGITAL · CSV starter · Version 1.0 draft**

## Included
- CSV holdings template with asset, symbol, network, wallet alias, quantity, entry price, current price, fees, notes
- Formula reference and metric definitions
- Privacy and data-entry checklist

## Suggested spreadsheet formulas
Assuming columns A:I match the CSV header, first data row is row 2:
- Cost basis (excluding fees): `=E2*F2`
- Current market value: `=E2*G2`
- Unrealized P&L (fees included): `=(E2*G2)-(E2*F2)-H2`
- Return % (guard zero cost): `=IF(E2*F2=0,0,((E2*G2)-(E2*F2)-H2)/(E2*F2))`
- Portfolio allocation: each row market value divided by sum of market values.

## Data dictionary
| Field | Meaning |
|---|---|
| asset | Friendly asset label |
| symbol | Market ticker |
| network | Chain/network name; specify precisely |
| wallet_alias | Non-identifying nickname, not address |
| quantity | Units held |
| average_entry_usd | Weighted average entry price |
| current_price_usd | User-entered or independently sourced quote |
| fees_usd | Fees tracked in USD |
| notes | Non-sensitive notes |

## Operating notes
- This is a tracker, not a tax calculation or investment recommendation.
- Quotes are manually supplied in this starter; do not assume real-time pricing.
- Never enter seed phrases, private keys, passwords, or full wallet addresses.
- Reconcile quantity and fees against trusted records; timestamp prices for historical comparison.
- CSV blank/example values are illustrative. Set up spreadsheet formulas and formatting after importing.
