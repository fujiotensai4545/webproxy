
from flask import Flask, render_template, request, redirect, url_for
from urllib.parse import urlparse, quote_plus
import os

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "change-this-secret-key"
)

# 閲覧を許可するドメイン
ALLOWED_DOMAINS = {
    "youtube.com",
    "www.youtube.com",
    "wikipedia.org",
    "www.wikipedia.org"
}

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/search", methods=["GET", "POST"])
def search():
    query = request.values.get("q", "").strip()

    if not query:
        return redirect(url_for("index"))

    search_url = (
        "https://www.google.com/search?q="
        + quote_plus(query)
    )

    return redirect(search_url)


@app.route("/open", methods=["POST"])
def open_site():
    target = request.form.get("url", "").strip()

    if not target:
        return redirect(url_for("index"))

    if "://" not in target:
        target = "https://" + target

    parsed = urlparse(target)

    if parsed.scheme != "https":
        return "HTTPS only", 400

    hostname = (parsed.hostname or "").lower()

    if not any(
        hostname == domain or hostname.endswith("." + domain)
        for domain in ALLOWED_DOMAINS
    ):
        return "This domain is not allowed.", 403

    return redirect(target)


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))

    app.run(
        host="0.0.0.0",
        port=port
    )
