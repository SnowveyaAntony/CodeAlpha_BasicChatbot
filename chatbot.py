# CodeAlpha Internship - Task 4
# Basic Chatbot - NOVA

def nova_response(user_input):
    user_input = user_input.lower().strip()

    if user_input == "hello" or user_input == "hi":
        return "Hi! How can I help you?"

    elif user_input == "how are you":
        return "I'm fine, thanks!"

    elif user_input == "what is your name":
        return "I'm NOVA, your chatbot."

    elif user_input == "help":
        return "You can say hello, ask how I am, ask my name, or say bye."

    elif user_input == "bye" or user_input == "goodbye":
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand that."


def main():
    print("=" * 50)
    print("                 NOVA")
    print("              BASIC CHATBOT")
    print("=" * 50)
    print("Type 'bye' to exit the chatbot.")

    while True:
        user_input = input("\nYou: ")

        response = nova_response(user_input)

        print("NOVA:", response)

        if user_input.lower().strip() in ["bye", "goodbye"]:
            break


if __name__ == "__main__":
    main()