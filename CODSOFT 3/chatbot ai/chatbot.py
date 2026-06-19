print("🤖 ChatBot: Hello! I am your chatbot.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("🤖 ChatBot: Hello! Nice to meet you.")

    elif "how are you" in user:
        print("🤖 ChatBot: I am fine. How about you?")

    elif "your name" in user:
        print("🤖 ChatBot: My name is CodSoft Bot.")

    elif "college" in user:
        print("🤖 ChatBot: College life is exciting!")

    elif "python" in user:
        print("🤖 ChatBot: Python is a powerful programming language.")

    elif user == "bye":
        print("🤖 ChatBot: Goodbye!")
        break

    else:
        print("🤖 ChatBot: Sorry, I don't understand.")
