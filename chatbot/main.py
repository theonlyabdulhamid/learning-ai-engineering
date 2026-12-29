from database import create_table
from chatbot import bot


def main():
    create_table()

    print("AI chatbot started!")
    print("Type 'exit' to quit")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        answer = bot(user_input)

        print("Bot:", answer)


if __name__ == "__main__":
    main()