def get_response(user_input):
    """Return a predefined reply based on user input."""
    text = user_input.lower().strip()

    if text in ("hello", "hi", "hey", "howdy"):
        return "Hi there! 👋 How can I help you today?"

    elif text in ("how are you", "how are you?", "how r u", "how do you do"):
        return "I'm doing great, thanks for asking! 😊 How about you?"

    elif text in ("i'm fine", "i am fine", "good", "i'm good", "fine"):
        return "Glad to hear that! 😄 Is there anything I can do for you?"

    elif text in ("what is your name", "what's your name", "who are you"):
        return "I'm ChatBot 🤖 — your friendly rule-based assistant!"

    elif text in ("what can you do", "help", "commands"):
        return (
            "I can respond to greetings, answer how I'm doing, tell you my name, "
            "and say goodbye. Try: hello, how are you, what's your name, bye."
        )

    elif text in ("bye", "goodbye", "see you", "exit", "quit"):
        return "Goodbye! 👋 Have a wonderful day!"

    else:
        return "Hmm, I didn't quite get that. 🤔 Try: hello, how are you, what's your name, or bye."


def main():
    print("=" * 45)
    print("       Welcome to ChatBot 🤖")
    print("  Type 'bye' or 'quit' to exit the chat.")
    print("=" * 45)

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            print("ChatBot: Please type something! 😅")
            continue

        response = get_response(user_input)
        print(f"ChatBot: {response}")

        # Exit the loop when the user says goodbye
        if user_input.lower().strip() in ("bye", "goodbye", "see you", "exit", "quit"):
            break


if __name__ == "__main__":
    main()