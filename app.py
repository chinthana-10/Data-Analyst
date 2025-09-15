from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Frequently Asked Questions (FAQ) database
FAQ = {
    "programs": "Iron Lady offers Leadership Bootcamp, Women in Tech, Mentorship Program.",
    "duration": "Most programs run 6–12 weeks depending on the program.",
    "mode": "We offer both online and offline cohorts — check the course page for next batch.",
    "certificate": "Yes — certificates are provided upon successful completion.",
    "mentors": "Mentors are industry leaders, info is available on the mentors page."
}

def answer_from_faq(text: str) -> str:
    """
    Return an FAQ answer based on keywords in the user's text.
    Priority: duration → mode → certificate → mentors → programs
    """
    t = text.lower()

    # 1. Duration (highest priority)
    if any(kw in t for kw in ["duration", "how long", "long is", "time", "weeks", "months", "period"]):
        return FAQ["duration"]

    # 2. Mode
    if any(kw in t for kw in ["online", "offline", "hybrid", "in-person", "in person", "mode", "class type"]):
        return FAQ["mode"]

    # 3. Certificate
    if any(kw in t for kw in ["certificate", "certificates", "certification", "proof", "completion"]):
        return FAQ["certificate"]

    # 4. Mentors
    if any(kw in t for kw in ["mentor", "mentors", "coach", "coaches", "trainer", "guide", "guides"]):
        return FAQ["mentors"]

    # 5. Programs (lowest priority to avoid overriding others)
    if any(kw in t for kw in ["program", "programs", "course", "courses", "offer", "offers", "training"]):
        return FAQ["programs"]

    return "Sorry, I don't know that yet — please ask about programs, duration, online/offline, certificates or mentors."

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user = data.get("message", "")
    response = answer_from_faq(user)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)
