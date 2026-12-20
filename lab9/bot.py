from enum import Enum, auto
import os
import sys
from telegram_api import TelegramAPI


class State(Enum):
    TOPIC = auto()
    QUESTION = auto()
    CONFIRM = auto()


TOPICS = [["Python", "ООП", "Тестирование"]]
CANCEL = [["Отмена"]]
CONFIRM = [["Подтвердить", "Отмена"]]


class StudyBot:
    def __init__(self):
        self.sessions = {}

    def handle(self, session, text):
        state, topic, question = self.sessions.get(
            session, (State.TOPIC, "", ""))
        if text in ("/start", "/cancel", "Отмена"):
            self.sessions.pop(session, None)
            return "Выберите тему учебного вопроса.", TOPICS

        if state is State.TOPIC:
            if text not in TOPICS[0]:
                return "Выберите тему из меню.", TOPICS
            self.sessions[session] = (State.QUESTION, text, "")
            return f"Тема: {text}. Введите вопрос.", CANCEL

        if state is State.QUESTION:
            if not text.strip() or len(text) > 500:
                return "Введите вопрос длиной 1–500 символов.", CANCEL
            self.sessions[session] = (State.CONFIRM, topic, text.strip())
            return f"Тема: {topic}\nВопрос: {text.strip()}\nПодтвердить?", CONFIRM

        if state is State.CONFIRM:
            if text != "Подтвердить":
                return "Нажмите «Подтвердить» или «Отмена».", CONFIRM
            self.sessions.pop(session, None)
            return f"Вопрос принят: {topic} — {question}", TOPICS

    def state(self, session):
        return self.sessions.get(session, (State.TOPIC, "", ""))[0]


def demo():
    bot = StudyBot()
    session = (1, 1)
    messages = ["/start", "Python", "Что такое генератор?",
                "Подтвердить", "ООП", "Отмена"]
    for message in messages:
        print("Пользователь:", message)
        answer, rows = bot.handle(session, message)
        print("Бот:", answer)
        print("Кнопки:", " / ".join(" | ".join(r) for r in rows))
        print("Состояние:", bot.state(session).name)


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        token = os.environ.get("BOT_TOKEN")
        if not token:
            sys.exit("Установите BOT_TOKEN или используйте --demo")
        TelegramAPI(token).poll(StudyBot().handle)
