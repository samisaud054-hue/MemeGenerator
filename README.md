# Motivational Meme Generator

A multimedia application that dynamically generates memes by overlaying a
motivational quote onto an image. Quotes are loaded from a variety of file
formats (`.txt`, `.docx`, `.pdf`, `.csv`) through a single unified interface,
and memes can be produced either from the command line or through a small
Flask web application.

The project ships with sample content: quotes attributed to *Xander the pup*
and friends, plus a set of sample images.

## Features

- Load quotes from **TXT, DOCX, PDF and CSV** files behind one `Ingestor`.
- Overlay a wrapped, readable caption on a random spot of a resized image.
- Generate a random meme, or supply your own image, body and author.
- A Flask web interface that can also caption an image fetched from a URL.
- A suite of unit tests covering the quote and meme engines.

## Project Structure

```
MemeGenerator/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── QuoteEngine/          # Loads quotes from many file types
│   ├── MemeEngine/           # Draws captions onto images (Pillow)
│   ├── _data/                # Sample quotes and images
│   │   ├── DogQuotes/        # DogQuotesTXT/DOCX/PDF/CSV
│   │   ├── SimpleLines/      # SimpleLines TXT/DOCX/PDF/CSV
│   │   └── photos/dog/       # Sample images (xander_1..4.jpg)
│   ├── fonts/                # Bundled TrueType font
│   ├── templates/            # Flask HTML templates
│   ├── main.py               # Command-line entry point
│   └── app.py                # Flask web application
└── tests/                    # Unit tests
```

## Setup

This project targets **Python 3.8+**. The PDF ingestor shells out to the
`pdftotext` command-line utility, so it must be installed and on your `PATH`.

Install `pdftotext` (part of *poppler*):

- macOS: `brew install poppler`
- Debian/Ubuntu: `sudo apt-get install poppler-utils`
- Windows: install the *poppler* binaries and add them to `PATH`

Create and activate a virtual environment, then install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

### Command line

Run from inside the `src/` directory. All three arguments are optional; any
omitted argument is filled in with a random selection from the sample data.

```bash
cd src

# Fully random meme
python main.py

# Custom quote (body requires author)
python main.py --body "Stay pawsitive" --author "Xander"

# Custom image, random quote
python main.py --path ./_data/photos/dog/xander_1.jpg
```

The program prints the path of the generated meme image.

### Web application

```bash
cd src
python app.py
```

Then open <http://localhost:5000> in a browser:

- `/` generates and shows a random meme.
- `/create` shows a form; submit an **image URL**, a **quote body** and an
  **author** to generate a custom meme. The image is downloaded with the
  `requests` library.

## Module Documentation

### `QuoteEngine`

Responsible for turning quote files into `QuoteModel` objects.

- **`quote_model.QuoteModel`** — a value object with `body` and `author`
  fields; its `__str__` renders as `"body text" - author`.
- **`ingestor_interface.IngestorInterface`** — an abstract base class (ABC)
  defining the strategy interface. It provides a complete `can_ingest`
  classmethod (using the `allowed_extensions` class variable) and a shared
  `_parse_line` helper, and declares an abstract `parse` method.
- **`text_ingestor.TextIngestor`** — parses `.txt` files using only the
  Python standard library.
- **`docx_ingestor.DocxIngestor`** — parses `.docx` files with
  **python-docx**.
- **`pdf_ingestor.PDFIngestor`** — parses `.pdf` files by piping them through
  the `pdftotext` CLI with the **subprocess** module, cleaning up the
  temporary text file afterwards.
- **`csv_ingestor.CSVIngestor`** — parses `.csv` files with **pandas**.
- **`ingestor.Ingestor`** — a facade that encapsulates all the concrete
  ingestors and dispatches a path to the first one that can handle it.
- **`exceptions`** — `UnsupportedFileTypeError` and `InvalidQuoteError`
  provide human-readable error messages.

Dependencies: `python-docx`, `pandas`, and the `pdftotext` CLI utility.

Example:

```python
from QuoteEngine import Ingestor
quotes = Ingestor.parse("_data/DogQuotes/DogQuotesCSV.csv")
print(quotes[0])          # "Chew the good chew" - Peanut
```

### `MemeEngine`

Responsible for image manipulation using **Pillow**.

- **`meme_engine.MemeEngine`** — loads an image, resizes it to a maximum
  width of 500px while preserving the aspect ratio, draws the caption (body
  and author) at a random location with an outline for readability, and saves
  the result. Works with JPEG and PNG images.

Signatures:

```python
MemeEngine(output_dir)                                 # output dir required
make_meme(img_path, text, author, width=500) -> str    # returns saved path
```

Dependencies: `Pillow`.

Example:

```python
from MemeEngine import MemeEngine
meme = MemeEngine("./tmp")
path = meme.make_meme("_data/photos/dog/xander_1.jpg", "Good boy", "Xander")
```

## Running the Tests

```bash
python -m unittest discover -s tests -v
```

## Error Handling

The program raises exceptions with human-readable messages on common error
cases, for example an unsupported file type (`UnsupportedFileTypeError`) or a
malformed quote line (`InvalidQuoteError`). Ingestible files are discovered
with `os.walk`.
