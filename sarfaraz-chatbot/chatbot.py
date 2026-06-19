def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input == "hello":
        return "Hi! How can I help you?"

    elif user_input == "how are you":
        return "I am fine, thanks for asking!"

    elif user_input == "what is your name":
        return "I am a Basic codealpha Chatbot."

    elif user_input == "bye":
        return "Goodbye! Have a great day."

    else:
        return "Sorry, I don't understand that."


def main():
    print("=== Basic Chatbot ===")
    print("Type 'bye' to exit.\n")

    while True:
        user_message = input("You: ")

        response = chatbot_response(user_message)
        print("Bot:", response)

        if user_message.lower() == "bye":
            break


if __name__ == "__main__":
    main()