from flask import Flask, render_template, request, jsonify
from chatbot import get_chatbot_response

app = Flask(__name__)


@app.route("/")
def home():
    """Renders the main student chat interface."""
    return render_template("index.html")


@app.route("/get_response", methods=["POST"])
def get_response():
    """
    Receives user query from the web interface,
    queries the Simple Reflex Agent from chatbot.py,
    and returns the response as JSON.
    """
    # Support both JSON payload and Form data
    data = request.get_json(silent=True) or request.form

    user_question = data.get("question", "").strip()

    if not user_question:
        return jsonify({"reply": "Please type a valid question."}), 400

    bot_reply = get_chatbot_response(user_question)
    return jsonify({"reply": bot_reply, "question": user_question})


if __name__ == "__main__":
    print("Starting College Enquiry Chatbot Web App at http://127.0.0.1:5000 ...")
    app.run(debug=True, host="127.0.0.1", port=5000)
