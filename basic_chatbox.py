from datetime import datetime


def chatbot():
    print("=" * 45)
    print("             Welcome to PyChat!")
    print("=" * 45)
    print("Hi! I'm PyChat, a simple Python chatbot.")
    print("Type 'help' to see what I can do.")
    print("Type 'bye' or 'exit' to end the conversation.\n")

    while True:
        user_input = input("You: ").strip().lower()

        # Greetings
        if user_input in ["hello", "hi", "hey"]:
            print("Bot: Hello! It's nice to meet you.")

        # How are you
        elif user_input == "how are you":
            print("Bot: I'm doing great! Thanks for asking.")

        # Introduce itself
        elif user_input in ["your name", "what is your name", "who are you"]:
            print("Bot: My name is PyChat. I'm a simple rule-based chatbot "
                  "created using Python.")

        # Explain capabilities
        elif user_input in ["what can you do", "what do you do"]:
            print("Bot: I can greet you, tell you the current time and date, "
                  "tell you a joke, and respond to a few simple questions.")

        # Current time
        elif user_input == "time":
            current_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot: The current time is {current_time}.")

        # Current date
        elif user_input == "date":
            current_date = datetime.now().strftime("%B %d, %Y")
            print(f"Bot: Today's date is {current_date}.")

        # Joke
        elif user_input == "joke":
            print("Bot: Why do programmers prefer dark mode?")
            print("Bot: Because light attracts bugs! 😄")

        # Thanks
        elif user_input in ["thanks", "thank you"]:
            print("Bot: You're welcome! 😊")

        # Help
        elif user_input == "help":
            print("\nBot: Here are the commands I understand:")
            print("  - hello / hi / hey")
            print("  - how are you")
            print("  - your name")
            print("  - what can you do")
            print("  - time")
            print("  - date")
            print("  - joke")
            print("  - thanks / thank you")
            print("  - bye / exit\n")

        # Exit
        elif user_input in ["bye", "exit"]:
            print("Bot: Goodbye! It was nice chatting with you. 👋")
            break

        # Unknown command
        else:
            print("Bot: I'm sorry, I don't understand that yet.")
            print("Bot: Type 'help' to see the commands I understand.")


chatbot()