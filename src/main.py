"""Command-line entry point for the Motivational Meme Generator.

Generates a captioned image from the command line. All three arguments are
optional; any argument that is omitted is chosen at random from the bundled
sample content.

Usage examples:
    python main.py
    python main.py --path ./_data/photos/dog/xander_1.jpg
    python main.py --body "Good boy" --author "Xander"
"""
import argparse
import os
import random

from MemeEngine import MemeEngine
from QuoteEngine import Ingestor, QuoteModel

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "_data")
OUTPUT_DIR = os.path.join(BASE_DIR, "tmp")


def _load_sample_quotes():
    """Ingest every bundled quote file and return the combined quotes."""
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
    return quotes


def _random_image():
    """Return the path to a random image from the bundled photo folder."""
    photos_dir = os.path.join(DATA_DIR, "photos", "dog")
    images = [
        os.path.join(root, name)
        for root, _, files in os.walk(photos_dir)
        for name in files
        if name.lower().endswith((".jpg", ".jpeg", ".png"))
    ]
    if not images:
        raise FileNotFoundError(f"No sample images found in {photos_dir}")
    return random.choice(images)


def generate_meme(path=None, body=None, author=None):
    """Generate a meme and return the path to the saved image.

    Args:
        path (str, optional): Image path. Random sample used if omitted.
        body (str, optional): Quote body. Random sample used if omitted.
        author (str, optional): Quote author. Required when ``body`` is set.

    Returns:
        str: The path of the generated meme image.

    Raises:
        ValueError: If ``body`` is supplied without ``author``.
    """
    img_path = path if path else _random_image()

    if body is None:
        quote = random.choice(_load_sample_quotes())
    else:
        if author is None:
            raise ValueError("An author is required when a body is provided.")
        quote = QuoteModel(body, author)

    meme = MemeEngine(OUTPUT_DIR)
    return meme.make_meme(img_path, quote.body, quote.author)


def _parse_args():
    """Parse the optional command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Generate a random (or custom) captioned meme."
    )
    parser.add_argument("--path", type=str, default=None,
                        help="Path to an image file.")
    parser.add_argument("--body", type=str, default=None,
                        help="Quote body to overlay on the image.")
    parser.add_argument("--author", type=str, default=None,
                        help="Author of the quote.")
    return parser.parse_args()


def main():
    """Parse CLI arguments, generate a meme, and print its path."""
    args = _parse_args()
    print(generate_meme(args.path, args.body, args.author))


if __name__ == "__main__":
    main()
