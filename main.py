from config import ASSISTANT_NAME
from commands import process_command


def run_assistant() -> None:
    print(f"{ASSISTANT_NAME} activated.")
    print("Type a command. Example: open youtube, time, date, open notepad, exit")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            print(f"{ASSISTANT_NAME}: Please type a command.")
            continue

        response = process_command(user_input)

        if response == "exit":
            print(f"{ASSISTANT_NAME}: Shutting down. Goodbye.")
            break

        print(f"{ASSISTANT_NAME}: {response}")


if __name__ == "__main__":
    run_assistant()