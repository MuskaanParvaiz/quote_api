from flask import Flask, jsonify, render_template
import random

app = Flask(__name__, static_folder="static", template_folder="templates")

QUOTES = [
    "Believe in yourself!",
    "Stay positive and work hard.",
    "Dream big and dare to fail.",
    "Push yourself, because no one else will do it for you.",
    "Success is not final, failure is not fatal: it is the courage to continue that counts."
]

@app.route("/")
def home():
    # Serves the HTML UI which fetches /quote
    return render_template("index.html")

@app.route("/quote")
def get_quote():
    return jsonify(quote=random.choice(QUOTES))

if __name__ == "__main__":
    # keep debug off by default; turn on when developing if you like
    app.run(host="0.0.0.0", port=8080)