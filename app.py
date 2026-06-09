from flask import Flask, render_template, request, jsonify
import json
import random

app = Flask(__name__)

with open("intents.json", "r") as file:
    data = json.load(file)

def get_response(message):
    message = message.lower()

    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            if pattern.lower() in message:
                return random.choice(intent["responses"])

    return "Sorry, I don't understand."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot():
    message = request.json["message"]
    response = get_response(message)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)