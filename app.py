from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ---- In-memory storage ----
questions = []
chat_messages = []
notifications = []
attendance = []
poll = {
    "question": "What's the most challenging topic today?",
    "options": ["Functions & Methods", "Object-Oriented Programming", "Database Integration"],
    "votes": [0, 0, 0]
}


# ---- Routes ----
@app.route("/")
def home():
    return render_template("index.html")


# ---- Q&A ----
@app.route("/ask", methods=["POST"])
def ask_question():
    data = request.json
    question = {
        "id": len(questions) + 1,
        "text": data["text"],
        "author": data.get("author", "Anonymous"),
        "votes": 0
    }
    questions.append(question)
    return jsonify({"success": True, "question": question})


@app.route("/questions", methods=["GET"])
def get_questions():
    return jsonify(questions)


@app.route("/vote/<int:qid>", methods=["POST"])
def vote_question(qid):
    for q in questions:
        if q["id"] == qid:
            q["votes"] += 1
            return jsonify({"success": True, "question": q})
    return jsonify({"success": False, "error": "Not found"}), 404


# ---- Chat ----
@app.route("/chat", methods=["POST"])
def send_chat():
    data = request.json
    message = {
        "id": len(chat_messages) + 1,
        "author": data.get("author", "Student"),
        "text": data["text"]
    }
    chat_messages.append(message)
    return jsonify({"success": True, "message": message})


@app.route("/chat", methods=["GET"])
def get_chat():
    return jsonify(chat_messages)


# ---- Attendance ----
@app.route("/attendance", methods=["POST"])
def mark_attendance():
    data = request.json
    entry = {
        "id": len(attendance) + 1,
        "name": data.get("name", "Anonymous"),
        "status": "present"
    }
    attendance.append(entry)
    return jsonify({"success": True, "entry": entry})


@app.route("/attendance", methods=["GET"])
def get_attendance():
    return jsonify(attendance)


# ---- Notifications ----
@app.route("/notify", methods=["POST"])
def add_notification():
    data = request.json
    note = {
        "id": len(notifications) + 1,
        "message": data["message"],
        "type": data.get("type", "info")
    }
    notifications.append(note)
    return jsonify({"success": True, "notification": note})


@app.route("/notifications", methods=["GET"])
def get_notifications():
    return jsonify(notifications)


# ---- Poll ----
@app.route("/poll", methods=["GET"])
def get_poll():
    return jsonify(poll)


@app.route("/poll/vote", methods=["POST"])
def vote_poll():
    data = request.json
    option = data.get("option")
    if option is not None and 0 <= option < len(poll["options"]):
        poll["votes"][option] += 1
        return jsonify({"success": True, "poll": poll})
    return jsonify({"success": False, "error": "Invalid option"}), 400


if __name__ == "__main__":
    app.run(debug=True)
