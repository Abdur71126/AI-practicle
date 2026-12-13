#Chatbot
def chatbot():
    print("chatbot : Hello! I am simple chatbot.")
    print("chatbot : Type 'bye' to exist")

    while True:
        user_input = input("You : ").lower()

        if "hello" in user_input or "hi" in user_input:
            print("chatbot : Hello! How can i help You?")

        elif "how are you" in user_input:
            print("chatbot : I am fine. Thank you for asking")

        elif "your name" in user_input or "who are you" in user_input:
            print("chatbot : I am rule-based chatbot")

        elif "help" in user_input:
            print("chatbot : I am answer simple pre-defined question")

        elif "thank" in user_input:
            print("chatbot : You are welcome")

        elif "bye" in user_input or  "exit" in user_input:
            print("Good bye! have a nice day.")
            break

        else:
            print("Sorry I dont understand that")

chatbot()
