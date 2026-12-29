from app.application.chat_service import ChatService


def run(providers: dict) -> None:
    service = ChatService(providers["local"]())
    current = "local"
    print(f"Models: {', '.join(providers)} | /use <name>, /clear, /exit")

    while True:
        try:
            text = input(f"\n[{current}] You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not text:
            continue
        if text == "/exit":
            break
        if text == "/clear":
            service.clear()
            print("History clear ho gayi")
        elif text.startswith("/use "):
            name = text.split(maxsplit=1)[1]
            if name in providers:
                service.switch(providers[name]())
                current = name
            else:
                print("Aisa model nahi hai")
        else:
            try:
                print(f"AI: {service.ask(text)}")
            except Exception as error:
                print(f"Error: {error}")
