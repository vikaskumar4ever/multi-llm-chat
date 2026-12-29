from app.domain.models import ChatModel, Message


class ChatService:
    def __init__(self, model: ChatModel):
        self._model = model
        self._history: list[Message] = []

    def ask(self, text: str) -> str:
        messages = self._history + [Message("user", text)]
        answer = self._model.reply(messages)
        # Error aaye to history kharab nahi hoti
        self._history = messages + [Message("assistant", answer)]
        return answer

    def switch(self, model: ChatModel) -> None:
        self._model = model

    def clear(self) -> None:
        self._history = []
