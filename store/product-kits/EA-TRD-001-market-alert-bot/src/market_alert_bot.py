"""EA-TRD-001 public-market price alert starter. No trading or account access."""
from __future__ import annotations
import json
import logging
import os
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
log = logging.getLogger("ea_market_alert")

API_BASE = os.getenv("MARKET_API_BASE", "https://api.binance.com")
SYMBOLS = [s.strip().upper() for s in os.getenv("SYMBOLS", "BTCUSDT,ETHUSDT").split(",") if s.strip()]
ALERT_ABOVE = float(os.getenv("ALERT_ABOVE_USD", "0"))
POLL_SECONDS = max(15, int(os.getenv("POLL_SECONDS", "60")))
DRY_RUN = os.getenv("DRY_RUN", "true").lower() != "false"
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")
COOLDOWN_SECONDS = max(60, int(os.getenv("ALERT_COOLDOWN_SECONDS", "900")))


def get_price(symbol: str) -> float:
    query = urlencode({"symbol": symbol})
    request = Request(f"{API_BASE.rstrip('/')}/api/v3/ticker/price?{query}",
                      headers={"User-Agent": "EA-MarketAlertBot/1.0"})
    with urlopen(request, timeout=10) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return float(payload["price"])


def send_alert(message: str) -> None:
    if DRY_RUN:
        log.info("[DRY RUN] Telegram alert would be sent: %s", message)
        return
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        raise RuntimeError("Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID to enable Telegram delivery.")
    body = json.dumps({"chat_id": TELEGRAM_CHAT_ID, "text": message}).encode()
    request = Request(
        f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage",
        data=body, headers={"Content-Type": "application/json"}, method="POST")
    with urlopen(request, timeout=10) as response:
        result = json.loads(response.read().decode("utf-8"))
    if not result.get("ok"):
        raise RuntimeError("Telegram API reported a failed send.")


def run() -> None:
    last_alert: dict[str, float] = {}
    log.info("Starting public-price monitor symbols=%s dry_run=%s", SYMBOLS, DRY_RUN)
    while True:
        for symbol in SYMBOLS:
            try:
                price = get_price(symbol)
                log.info("%s price=%s", symbol, price)
                if ALERT_ABOVE > 0 and price >= ALERT_ABOVE:
                    now = time.time()
                    if now - last_alert.get(symbol, 0) >= COOLDOWN_SECONDS:
                        send_alert(f"EA Market Alert: {symbol} reached {price:.8f} (threshold {ALERT_ABOVE:.8f}).")
                        last_alert[symbol] = now
            except Exception:
                log.exception("Could not process symbol %s", symbol)
        time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        log.info("Stopped by operator.")
