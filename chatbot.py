import json
import random
import re

# Load intents
with open("intents.json") as file:
    data = json.load(file)

def preprocess(text):
    """Lowercase and remove special characters"""
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return text

def get_response(user_input):
    user_input = preprocess(user_input)
    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            if preprocess(pattern) in user_input:
                return random.choice(intent["responses"])
    return "I'm sorry, I didn't understand that. Can you rephrase?"

def chat():
    print("🤖 Customer Service Chatbot (type 'quit' to exit)")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            print("Bot: Goodbye! Have a great day!")
            break
        response = get_response(user_input)
        print(f"Bot: {response}")

if __name__ == "__main__":
    chat()
