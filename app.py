from flask import Flask, render_template

app = Flask(__name__)

# ---------------- HOME PAGE ----------------
@app.route("/")
def home():
    return """
    <h1>Samrat's Website</h1>
    <a href="/do-you-love-me">Open Love Page ❤️</a>
    """

# ------------- LOVE PAGE -------------------
@app.route("/do-you-love-me")
def do_you_love_me():
    return render_template("do_you_love_me.html")

# ------------- RUN APP ---------------------
if __name__ == "__main__":
    app.run(debug=True)
