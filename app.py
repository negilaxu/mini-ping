from ipaddress import ip_address
import random
from socket import SOCK_STREAM, getaddrinfo
import time
from urllib.parse import urlsplit

import requests
from flask import Flask, render_template, request

app = Flask(__name__)


def is_public_http_url(url):
    if len(url) > 2048:
        return False

    try:
        parsed_url = urlsplit(url)
        port = parsed_url.port
    except ValueError:
        return False

    scheme = parsed_url.scheme.lower()
    hostname = parsed_url.hostname
    default_port = 80 if scheme == "http" else 443

    if (
        scheme not in ("http", "https")
        or not hostname
        or parsed_url.username is not None
        or parsed_url.password is not None
        or port not in (None, default_port)
    ):
        return False

    try:
        try:
            addresses = {ip_address(hostname)}
        except ValueError:
            addresses = {
                ip_address(address[4][0].split("%", 1)[0])
                for address in getaddrinfo(
                    hostname,
                    default_port,
                    type=SOCK_STREAM,
                )
            }
    except (OSError, ValueError):
        return False

    return bool(addresses) and all(address.is_global for address in addresses)


@app.route("/")
def home():
    color = random.choice(["Red", "Green", "Blue"])
    panels = [
        {"title": "Anthropic", "url": "https://www.anthropic.com/"},
        {"title": "ChatGPT", "url": "https://chatgpt.com/"},
        {"title": "OpenAI", "url": "https://openai.com/"},
        {"title": "ABC News", "url": "https://www.abcnews.com"},
        {"title": "Fox News", "url": "https://www.foxnews.com/"},
        {"title": "Republic", "url": "https://www.republicworld.com/"},
        {"title": "Error", "url": "https://#.com/"},
    ]
    return render_template("home.html", panels=panels)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/check", methods=["GET", "POST"])
def check_url():
    submitted_url = ""
    result = None
    error = None

    if request.method == "POST":
        submitted_url = request.form.get("url", "").strip()

        if not is_public_http_url(submitted_url):
            error = "Enter a valid public HTTP or HTTPS URL using port 80 or 443."
        else:
            start_time = time.perf_counter()
            try:
                with requests.get(
                    submitted_url,
                    allow_redirects=False,
                    stream=True,
                    timeout=(3, 5),
                ) as response:
                    result = {
                        "status_code": response.status_code,
                        "duration_ms": round(
                            (time.perf_counter() - start_time) * 1000
                        ),
                    }
            except requests.RequestException:
                error = "Could not reach that URL. Check the address and try again."

    return render_template(
        "check.html",
        submitted_url=submitted_url,
        result=result,
        error=error,
    )


@app.route("/ping")
def ping():
    url = request.args.get("url")
    start_time = time.time()
    r = requests.get(url)
    end_time = time.time()

    diff_time = int((end_time - start_time) * 1000)

    return {"url": url, "code": r.status_code, "speed": diff_time}
