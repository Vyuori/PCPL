import os
import sys
from telegram_api import TelegramAPI


MENU = [["Формулы", "Python"], ["Помощь"]]
ANSWERS = {
    "Формулы": "Прямоугольник: S = a × b; круг: S = πr².",
    "Python": "def объявляет функцию; class объявляет класс.",
    "Помощь": "Выберите кнопку меню. /start возвращает в меню.",
}


def handle(session, text):
    if text in ("/start", "/help"):
        return "Учебный помощник. Выберите раздел.", MENU
    return ANSWERS.get(text, "Неизвестная команда. Выберите кнопку."), MENU


def demo():
    session = (1, 1)
    for message in ("/start", "Формулы", "Python", "Помощь", "?"):
        text, rows = handle(session, message)
        print(f"Пользователь: {message}")
        print(f"Бот: {text}")
        print("Кнопки:", " / ".join(" | ".join(r) for r in rows))


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        token = os.environ.get("BOT_TOKEN")
        if not token:
            sys.exit("Установите BOT_TOKEN или используйте --demo")
        TelegramAPI(token).poll(handle)
