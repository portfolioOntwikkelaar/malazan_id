from flask import Flask, render_template
from data import characters

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", characters=characters)

@app.route("/character/<name>")
def character(name):
    char = next((c for c in characters if c["name"] == name), None)
    return render_template("character.html", character=char)

if __name__ == "__main__":
    app.run(debug=True)