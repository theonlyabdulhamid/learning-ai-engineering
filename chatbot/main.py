from database import create_table
import chatbot


def main():
    create_table()

    print("AI chatbot started!")
    print("Type 'exit' to quit")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        answer = chatbot.bot(user_input)

        print("Bot:", answer)


if __name__ == "__main__":
    main()
    print("total tokens used:",chatbot.total_tokens) 