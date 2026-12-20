import unittest
from bot import StudyBot, State


class FSMTests(unittest.TestCase):
    def setUp(self):
        self.bot = StudyBot()
        self.user = (1, 1)

    def test_three_states(self):
        self.assertIs(self.bot.state(self.user), State.TOPIC)
        self.bot.handle(self.user, "Python")
        self.assertIs(self.bot.state(self.user), State.QUESTION)
        self.bot.handle(self.user, "Что такое генератор?")
        self.assertIs(self.bot.state(self.user), State.CONFIRM)
        answer, _ = self.bot.handle(self.user, "Подтвердить")
        self.assertIn("Вопрос принят", answer)
        self.assertIs(self.bot.state(self.user), State.TOPIC)

    def test_invalid_input(self):
        self.bot.handle(self.user, "Python")
        self.bot.handle(self.user, "")
        self.assertIs(self.bot.state(self.user), State.QUESTION)
        self.bot.handle(self.user, "Вопрос")
        self.bot.handle(self.user, "Неверно")
        self.assertIs(self.bot.state(self.user), State.CONFIRM)

    def test_cancel(self):
        self.bot.handle(self.user, "ООП")
        self.bot.handle(self.user, "Отмена")
        self.assertIs(self.bot.state(self.user), State.TOPIC)

    def test_independent_sessions(self):
        self.bot.handle(self.user, "Python")
        self.assertIs(self.bot.state((1, 2)), State.TOPIC)
        self.assertIs(self.bot.state(self.user), State.QUESTION)


if __name__ == "__main__":
    unittest.main()
