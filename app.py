from flask import Flask, request, jsonify
from chatbot import chatbot_response

app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return "Chatbot is running successfully!"

# Chat route
@app.route("/chat", methods=["GET", "POST"])
def chat():
    if request.method == "GET":
        return "Use POST method to chat with the bot"

    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"error": "No message provided"}), 400

    user_input = data["message"]
    response = chatbot_response(user_input)

    return jsonify({"response": response})

# Run server
if __name__ == "__main__":
    app.run(debug=True)