responses = {
    "hello": "Hi there! How can I help you?",
    "hi": "Hello! Nice to meet you.",
    "how are you": "I'm just code, but I'm running great!",
    "what is your name": "I'm DecodeBot, a rule-based chatbot.",
    "help": "Try: hello, how are you, what is your name, bye",
    "thanks": "You're welcome!",
}

print("DecodeBot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower().strip()

    if user_input == "bye":
        print("DecodeBot: Goodbye!")
        break

    print("DecodeBot:", responses.get(user_input, "Sorry, I do not understand."))