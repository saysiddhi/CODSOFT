# Simple Rule-Based Chatbot

def chatbot():
    print("Chatbot: Hi! I'm a simple chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()   # Convert to lowercase for easy matching

        # Exit condition
        if "bye" in user_input:
            print("Chatbot: Goodbye! Have a great day 😊")
            break

        # Greetings
        elif "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hello! How can I help you today?")

        # Asking name
        elif "your name" in user_input:
            print("Chatbot: I'm a simple chatbot created with Python.")

        # Time related
        elif "time" in user_input:
            from datetime import datetime
            now = datetime.now().strftime("%H:%M:%S")
            print(f"Chatbot: The current time is {now}")

        # Weather (just a dummy response)
        elif "weather" in user_input:
            print("Chatbot: I can't check the weather yet, but I hope it's nice where you are 🌤")

        # Default response
        else:
            print("Chatbot: Sorry, I didn’t understand that. Can you rephrase?")

# Run the chatbot
chatbot()
