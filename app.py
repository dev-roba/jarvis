from core.agent import Agent


def main():
    agent = Agent()

    print("Jarvis is online.")
    print("Type 'exit' to quit.\n")

    while True:
        prompt = input("You > ")

        if prompt.lower() in {"exit", "quit"}:
            print("\nGoodbye.\n")
            break

        try:
            response = agent.handle(prompt)
            print(f"\nJarvis > {response}\n")

        except KeyboardInterrupt:
            print("\nCancelled.\n")

        except Exception as e:
            print(f"\nError: {e}\n")


if __name__ == "__main__":
    main()