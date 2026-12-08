import random
import time
import requests
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    color = random.choice(["Red", "Green", "Blue"])
    panels = [
        {"title": "Google", "url": "https://www.google.com/in"},
        {"title": "YouTube", "url": "https://www.youtube.com"},
        {"title": "X", "url": "https://x.com/"},
        {"title": "BBC News", "url": "https://www.bbc.com/news"},
    ]
    return render_template("home.html", panels=panels)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/ping")
def ping():
    url = request.args.get("url")
    start_time = time.time()
    r = requests.get(url)
    end_time = time.time()

    diff_time = int((end_time - start_time) * 1000)

    return {"url": url, "code": r.status_code, "speed": diff_time}
