import sqlite3
from flask import Flask, render_template, request, jsonify
import json
import random

app = Flask(__name__)

with open("intents.json", "r") as file:
    data = json.load(file)

def get_response(message):

    message = message.lower()

    conn = sqlite3.connect("college.db")
    cursor = conn.cursor()

    topics = [
        "courses",
        "admission",
        "fees",
        "hostel",
        "placement"
    ]

    for topic in topics:

        if topic in message:

            cursor.execute(
                "SELECT response FROM college_info WHERE topic=?",
                (topic,)
            )

            result = cursor.fetchone()

            conn.close()

            if result:
                return result[0]

    conn.close()

    return "Sorry, I don't understand your question."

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