from flask import Flask, render_template

app = Flask(__name__)

FILTERS = ["All", "Open", "Closed"]


@app.get("/")
def index():
    return render_template("index.html", filters=FILTERS)
