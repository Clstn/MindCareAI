from flask import Flask, render_template, request
import csv
from collections import Counter

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/tracker", methods=["GET", "POST"])
def tracker():

    if request.method == "POST":

        mood = request.form["mood"]
        note = request.form["note"]

        with open("mood_data.csv", "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([mood, note])

        print("Mood:", mood)
        print("Note:", note)

        return render_template(
            "tracker.html",
            message="✅ Mood Saved Successfully!"
        )

    return render_template("tracker.html")

@app.route("/chatbot", methods=["GET","POST"])
def chatbot():

    response = ""

    if request.method == "POST":

        message = request.form["message"].lower()

        if "sad" in message:
            response = "I'm sorry you're feeling sad. Remember that difficult days are temporary. Try talking to someone you trust and take time to rest. 💙"

        elif "happy" in message:
            response = "That's wonderful! Keep doing the things that make you happy and don't forget to share your positivity with others. 😊"

        elif "stress" in message:
            response = "Stress can be overwhelming. Try taking deep breaths, organizing your tasks, and giving yourself short breaks. 🌿"

        elif "angry" in message:
            response = "Take a few slow breaths before reacting. Giving yourself a little time can help you respond more calmly. ❤️"

        elif "anxious" in message:
            response = "Anxiety can be difficult. Focus on your breathing and remember that you don't have to face everything all at once. 🌼"

        else:
            response = "Thank you for sharing your feelings. Remember to take care of yourself every day. 💙"

    return render_template("chatbot.html", response=response)

@app.route("/analytics")
def analytics():

    moods = []

    with open("mood_data.csv", "r", encoding="utf-8") as file:

        reader = csv.reader(file)

        for row in reader:

            if len(row) > 0:

                moods.append(row[0])

    mood_count = Counter(moods)

    return render_template(
        "analytics.html",
        mood_count=mood_count
    )


@app.route("/history")
def history():

    moods = []

    with open("mood_data.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file)

        for row in reader:
            moods.append(row)

    return render_template("history.html", moods=moods)


@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)