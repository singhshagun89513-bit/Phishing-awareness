from flask import Flask, render_template, request

app = Flask(__name__)

# Example dataset
websites = [
    {"url": "https://www.google.com", "type": "real"},
    {"url": "http://googIe-login.com", "type": "phishing"},
    {"url": "https://secure-bank.com", "type": "real"},
    {"url": "http://secure-bank-login.net", "type": "phishing"}
]

@app.route("/")
def home():
    return render_template("index.html", sites=websites)

@app.route("/check", methods=["POST"])
def check():
    choice = request.form.get("site")
    site = next((s for s in websites if s["url"] == choice), None)
    if site:
        return f"This site is {site['type']}!"
    return "Site not found."

# ✅ Quiz route must be above app.run
@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if request.method == "POST":
        answer = request.form.get("answer")
        if answer == "phishing":
            return "✅ Correct! That site is phishing."
        else:
            return "❌ Oops! That site is real."
    return render_template("quiz.html")

if __name__ == "__main__":
    app.run(debug=True)
