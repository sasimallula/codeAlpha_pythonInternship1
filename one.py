
# Simple Rule-Based Chatbot

def chatbot():
    print("Welcome to Chatbot!")
    print("You can say hello, how are you, or bye.")

    while True:
        user = input("\nYou: ").lower()

        if user == "hello":
            print("Bot: Hi!")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

chatbot()
