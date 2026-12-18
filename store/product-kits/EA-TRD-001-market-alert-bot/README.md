# EA-TRD-001 — Binance & Bitget Telegram Market Alert Bot
**EA DIGITAL · Python starter · v1.0 source draft**

## Scope
Poll public Binance spot ticker endpoints and send threshold alerts through a Telegram bot. The source is exchange-account independent: no API key, private account endpoint, order placement, or auto-trading is implemented. The included default is dry-run.

## Requirements
- Python 3.10+
- Internet access to the selected public market API
- Telegram bot token and chat ID only if live alert delivery is enabled

## Run
From this folder:
```bash
python src/market_alert_bot.py
```
Defaults are BTCUSDT and ETHUSDT, a 60-second poll interval, and `DRY_RUN=true`. Configure environment variables before running:
- `SYMBOLS=BTCUSDT,ETHUSDT`
- `ALERT_ABOVE_USD=0` (0 disables threshold alert condition)
- `POLL_SECONDS=60` (minimum 15)
- `ALERT_COOLDOWN_SECONDS=900` (minimum 60)
- `DRY_RUN=true` (recommended while testing)
- `MARKET_API_BASE=https://api.binance.com`
- `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` (keep secrets outside source control)

## Validation checklist
- [ ] Run first with dry-run and verify public prices are logged.
- [ ] Confirm selected symbols are valid for the chosen API.
- [ ] Test Telegram delivery with a low-stakes test chat only after setting secrets in environment.
- [ ] Confirm cooldown prevents repeated notifications.
- [ ] Review API rate limits and availability before extended operation.

## Limitations / risk
Market data can be delayed, unavailable, or inconsistent. Alerts are informational, not financial advice. This starter has a simple fixed threshold, no strategy evaluation, no guarantee of delivery, and no trading execution. Never commit bot tokens or credentials. Use another adapter for Bitget's public API; the current default adapter is Binance public ticker only, despite the product's planned Binance/Bitget positioning.
