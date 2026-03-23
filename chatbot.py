import json

with open('intents.json') as f:
    intents = json.load(f)

memory = {}

def get_intent(user_input):
    user_input = user_input.lower()
    for intent, words in intents.items():
        for word in words:
            if word in user_input:
                return intent
    return "unknown"

def chatbot_response(user_input, user_id="user"):
    intent = get_intent(user_input)

    if user_id not in memory:
        memory[user_id] = []

    memory[user_id].append(user_input)

    if intent == "greetings":
        return "Hello! How can I help you?"
    elif intent == "order":
        return "Can you tell me your order ID?"
    elif intent == "help":
        if "order" in " ".join(memory[user_id]):
            return "I see you're asking about an order. Please provide ID."
        return "Sure! What do you need help with?"
    elif intent == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand."