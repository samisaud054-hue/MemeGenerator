"""Flask web interface for the Motivational Meme Generator.

Serves a randomly generated meme and lets a user create one from a remote
image URL together with a custom quote body and author.
"""
import os
import random

import requests
from flask import Flask, abort, render_template, request

from MemeEngine import MemeEngine
from QuoteEngine import Ingestor

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "_data")
STATIC_DIR = os.path.join(BASE_DIR, "static")

meme = MemeEngine(STATIC_DIR)


def setup():
    """Load all bundled quotes and image paths for random selection.

    Returns:
        tuple: (list of QuoteModel, list of image path strings).
    """
    quote_files = [
        os.path.join(DATA_DIR, "DogQuotes", "DogQuotesTXT.txt"),
        os.path.join(DATA_DIR, "DogQuotes", "DogQuotesDOCX.docx"),
        os.path.join(DATA_DIR, "DogQuotes", "DogQuotesPDF.pdf"),
        os.path.join(DATA_DIR, "DogQuotes", "DogQuotesCSV.csv"),
        os.path.join(DATA_DIR, "SimpleLines", "SimpleLines.txt"),
        os.path.join(DATA_DIR, "SimpleLines", "SimpleLines.docx"),
        os.path.join(DATA_DIR, "SimpleLines", "SimpleLines.pdf"),
        os.path.join(DATA_DIR, "SimpleLines", "SimpleLines.csv"),
    ]

    quotes = []
    for quote_file in quote_files:
        if os.path.exists(quote_file):
            quotes.extend(Ingestor.parse(quote_file))

    images_path = os.path.join(DATA_DIR, "photos", "dog")
    imgs = [
        os.path.join(root, name)
        for root, _, files in os.walk(images_path)
        for name in files
        if name.lower().endswith((".jpg", ".jpeg", ".png"))
    ]
    return quotes, imgs


quotes, imgs = setup()


@app.route("/")
def meme_rand():
    """Generate and display a random meme."""
    img = random.choice(imgs)
    quote = random.choice(quotes)
    path = meme.make_meme(img, quote.body, quote.author)
    return render_template("meme.html", path=_static_url(path))


@app.route("/create", methods=["GET"])
def meme_form():
    """Render the form for creating a user-defined meme."""
    return render_template("meme_form.html")


@app.route("/create", methods=["POST"])
def meme_post():
    """Create a user-defined meme from a submitted image URL and quote."""
    image_url = request.form.get("image_url", "").strip()
    body = request.form.get("body", "").strip()
    author = request.form.get("author", "").strip()

    if not image_url:
        abort(400, "An image URL is required.")

    tmp_path = os.path.join(BASE_DIR, f"tmp_{random.randint(0, 10**9)}.png")
    try:
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()
        with open(tmp_path, "wb") as image_file:
            image_file.write(response.content)
        path = meme.make_meme(tmp_path, body, author)
    except requests.RequestException:
        abort(400, "Could not download the image from the provided URL.")
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    return render_template("meme.html", path=_static_url(path))


def _static_url(path):
    """Convert an absolute static file path to a browser-servable URL."""
    return "/static/" + os.path.basename(path)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
