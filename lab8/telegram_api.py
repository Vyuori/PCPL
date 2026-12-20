"""Минимальный клиент официального Telegram Bot API."""
import json
from urllib.request import Request, urlopen
from urllib.error import URLError
from time import sleep


class TelegramAPI:
    def __init__(self, token):
        if not token:
            raise ValueError("Установите переменную BOT_TOKEN")
        self.base = f"https://api.telegram.org/bot{token}/"

    def call(self, method, **params):
        payload = json.dumps(params).encode("utf-8")
        request = Request(self.base + method, data=payload,
                          headers={"Content-Type": "application/json"})
        try:
            with urlopen(request, timeout=40) as response:
                data = json.load(response)
        except (URLError, TimeoutError):
            raise RuntimeError("Ошибка запроса к Telegram") from None
        if not data.get("ok"):
            raise RuntimeError("Telegram отклонил запрос")
        return data["result"]

    def send(self, chat_id, text, rows):
        markup = {"keyboard": [[{"text": b} for b in row]
                               for row in rows],
                  "resize_keyboard": True}
        return self.call("sendMessage", chat_id=chat_id, text=text,
                         reply_markup=markup)

    def poll(self, handler):
        offset = 0
        while True:
            try:
                updates = self.call("getUpdates", offset=offset,
                                    timeout=25,
                                    allowed_updates=["message"])
                for update in updates:
                    message = update.get("message", {})
                    if "text" in message:
                        chat = message["chat"]["id"]
                        user = message.get("from", {}).get("id", chat)
                        text, rows = handler((chat, user), message["text"])
                        self.send(chat, text, rows)
                    offset = update["update_id"] + 1
            except RuntimeError as err:
                print(err)
                sleep(3)
