from agent import agent

def main():
    print("Research Agent (type 'exit' to quit)")
    print("-" * 40)

    # Створюємо конфігурацію сесії.
    # thread_id може бути будь-яким унікальним рядком.
    config = {"configurable": {"thread_id": "session_1"}}

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("exit", "quit"):
            print("Goodbye!")
            break

        # Додаємо config=config у виклик stream
        for chunk in agent.stream(
                {"messages": [("user", user_input)]},
                config=config,
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for msg in chunk["agent"]["messages"]:
                    if hasattr(msg, "content") and msg.content:
                        print(f"\nAgent: {msg.content}")

if __name__ == "__main__":
    main()