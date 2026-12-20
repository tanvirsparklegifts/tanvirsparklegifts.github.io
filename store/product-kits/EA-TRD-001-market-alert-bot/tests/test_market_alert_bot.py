"""Offline unit tests for EA-TRD-001. No network calls or trading actions."""
import importlib.util
import json
import pathlib
import unittest
from unittest.mock import patch

SOURCE = pathlib.Path(__file__).parents[1] / "src" / "market_alert_bot.py"
SPEC = importlib.util.spec_from_file_location("market_alert_bot", SOURCE)
bot = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bot)


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


class MarketAlertBotTests(unittest.TestCase):
    def test_get_price_parses_public_ticker_response(self):
        with patch.object(bot, "urlopen", return_value=FakeResponse({"symbol": "BTCUSDT", "price": "65000.12"})) as request:
            self.assertEqual(bot.get_price("BTCUSDT"), 65000.12)
            self.assertIn("symbol=BTCUSDT", request.call_args.args[0].full_url)

    def test_dry_run_does_not_call_network(self):
        with patch.object(bot, "urlopen") as request, patch.object(bot.log, "info") as log:
            bot.DRY_RUN = True
            bot.send_alert("unit test")
            request.assert_not_called()
            log.assert_called_once()

    def test_live_send_requires_credentials(self):
        old = (bot.DRY_RUN, bot.TELEGRAM_TOKEN, bot.TELEGRAM_CHAT_ID)
        try:
            bot.DRY_RUN = False
            bot.TELEGRAM_TOKEN = ""
            bot.TELEGRAM_CHAT_ID = ""
            with self.assertRaisesRegex(RuntimeError, "TELEGRAM_BOT_TOKEN"):
                bot.send_alert("unit test")
        finally:
            bot.DRY_RUN, bot.TELEGRAM_TOKEN, bot.TELEGRAM_CHAT_ID = old

    def test_telegram_success_response_is_accepted(self):
        old = (bot.DRY_RUN, bot.TELEGRAM_TOKEN, bot.TELEGRAM_CHAT_ID)
        try:
            bot.DRY_RUN = False
            bot.TELEGRAM_TOKEN = "test-token"
            bot.TELEGRAM_CHAT_ID = "test-chat"
            with patch.object(bot, "urlopen", return_value=FakeResponse({"ok": True})) as request:
                bot.send_alert("unit test")
                self.assertIn("sendMessage", request.call_args.args[0].full_url)
        finally:
            bot.DRY_RUN, bot.TELEGRAM_TOKEN, bot.TELEGRAM_CHAT_ID = old

    def test_telegram_error_response_fails_closed(self):
        old = (bot.DRY_RUN, bot.TELEGRAM_TOKEN, bot.TELEGRAM_CHAT_ID)
        try:
            bot.DRY_RUN = False
            bot.TELEGRAM_TOKEN = "test-token"
            bot.TELEGRAM_CHAT_ID = "test-chat"
            with patch.object(bot, "urlopen", return_value=FakeResponse({"ok": False})):
                with self.assertRaisesRegex(RuntimeError, "failed send"):
                    bot.send_alert("unit test")
        finally:
            bot.DRY_RUN, bot.TELEGRAM_TOKEN, bot.TELEGRAM_CHAT_ID = old


if __name__ == "__main__":
    unittest.main()
