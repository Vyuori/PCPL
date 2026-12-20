import unittest
from unittest.mock import patch
from bot import handle, MENU
from telegram_api import TelegramAPI


class BotTests(unittest.TestCase):
    def test_start(self):
        text, rows = handle((1, 1), "/start")
        self.assertIn("помощник", text)
        self.assertEqual(rows, MENU)

    def test_button(self):
        self.assertIn("π", handle((1, 1), "Формулы")[0])
        self.assertIn("class", handle((1, 1), "Python")[0])

    def test_unknown(self):
        self.assertIn("Неизвестная", handle((1, 1), "?")[0])

    def test_api_keyboard(self):
        api = TelegramAPI("offline-test")
        with patch.object(api, "call") as call:
            api.send(1, "Меню", MENU)
            method, = call.call_args.args
            self.assertEqual(method, "sendMessage")
            self.assertEqual(call.call_args.kwargs["reply_markup"]
                             ["keyboard"][0][0]["text"], "Формулы")


if __name__ == "__main__":
    unittest.main()
