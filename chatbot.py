print("Chatbot: Hello! Type 'bye' to exit")

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Chatbot: Goodbye!")
        break
    elif "hi" in user or "hello" in user:
        print("Chatbot: Hello! How can I help?")
    elif "order" in user:
        print("Chatbot: Please share your Order ID.")
    elif "refund" in user:
        print("Chatbot: Refund takes 5-7 days.")
    else:
        print("Chatbot: Sorry, I don't understand.")