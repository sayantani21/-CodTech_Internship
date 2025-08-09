import random

responses = {
    "hi": "Hello! How can I help you today?",
    "how are you": "I'm a bot, but I'm doing great!",
    "what's your name":"I'm a simple chatbot created by sayantani!"
    "bye" "Goodbye! Have a nice day!",
}

while True:
    user_input = input("You: ").lower()
    if user_input in responses:
        print("Bot:", responses[user_input])
    elif user_input == "exit":
        print("Bot: Chatbot session ended.")
        break
    else:
        print("Bot: I'm not sure how to respond to that.")
