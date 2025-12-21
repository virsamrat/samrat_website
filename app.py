from flask import Flask, render_template

app = Flask(__name__)

# ========= YAHAN SIRF TEXT CHANGE HOGA =========
WEBSITE_NAME = "samrat's first website"
NAME = "Vir Samrat"
INSTAGRAM = "samratvir"
HOBBY = "still finding"
ABOUT = "A AGNOSTIC WHO WANTS EVERYTHING . AND FINDING OWN QUESTIONS ANSWER WITH OWN EXPERIANCE"

TOP_10_THOUGHTS = [
    "Truth is personal",
    "Experience is the real teacher",
    "Question everything",
    "Freedom of mind matters",
    "Knowledge over belief",
    "Growth needs pain",
    "Reality > illusion",
    "Silence teaches a lot",
    "Self discovery is power",
    "Nothing is permanent"
]
# ==============================================


# 🔹 HOME PAGE (purana jaisa ka taisa)
@app.route("/")
def home():
    return f"""
    <html>
    <head>
        <title>{WEBSITE_NAME}</title>
        <style>
            body {{
                background:#0f0f0f;
                color:white;
                font-family:Arial;
                padding:20px;
            }}
            a {{ color:#00ffcc; }}
            .box {{
                border:1px solid #333;
                padding:15px;
                margin-top:20px;
            }}
        </style>
    </head>
    <body>

        <h1>{WEBSITE_NAME}</h1>

        <p><b>Name:</b> {NAME}</p>
        <p><b>Instagram:</b>
            <a href="https://instagram.com/{INSTAGRAM}" target="_blank">
            @{INSTAGRAM}
            </a>
        </p>
        <p><b>Hobby:</b> {HOBBY}</p>

        <div class="box">
            <h3>About Me</h3>
            <p>{ABOUT}</p>
        </div>

        <div class="box">
            <h3>Top 10 Thoughts</h3>
            <ol>
                {''.join(f"<li>{t}</li>" for t in TOP_10_THOUGHTS)}
            </ol>
        </div>

        <p style="margin-top:40px;">© 2025 | Made with Python</p>

        <!-- 🔗 NEW PAGE LINK -->
        <p><a href="/do-you-love-me">Open Love Page ❤️</a></p>

    </body>
    </html>
    """


# 🔥 NEW PAGE (yahin add karna tha — bas itna)
@app.route("/do-you-love-me")
def do_you_love_me():
    return render_template("do_you_love_me.html")



# 🔹 RUN
if __name__ == "__main__":
    app.run(debug=True)
