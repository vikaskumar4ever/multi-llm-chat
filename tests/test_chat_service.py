import unittest

from app.application.chat_service import ChatService


class FakeModel:
    def reply(self, history):
        return f"messages={len(history)}"


class ChatServiceTest(unittest.TestCase):
    def test_history_and_clear(self):
        service = ChatService(FakeModel())
        self.assertEqual(service.ask("hi"), "messages=1")
        self.assertEqual(service.ask("again"), "messages=3")
        service.clear()
        self.assertEqual(service.ask("new"), "messages=1")


if __name__ == "__main__":
    unittest.main()
