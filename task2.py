def get_response(user_input):
    user_input = user_input.lower()   # Normalize input

    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand that."

def chatbot():
    print("Chatbot: Hello! Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")

        response = get_response(user_input)
        print("Chatbot:", response)

        if user_input.lower() == "bye":
            break

# Run the chatbot
chatbot()
