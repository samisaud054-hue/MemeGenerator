"""Quote Engine package.

Loads quotes from a variety of file types (``.txt``, ``.docx``, ``.pdf``
and ``.csv``) into a common :class:`QuoteModel` representation.

Public API:
    QuoteModel          -- value object holding a quote body and author.
    IngestorInterface   -- abstract strategy base class for ingestors.
    TextIngestor        -- parses ``.txt`` files.
    DocxIngestor        -- parses ``.docx`` files.
    PDFIngestor         -- parses ``.pdf`` files.
    CSVIngestor         -- parses ``.csv`` files.
    Ingestor            -- facade that dispatches to the right ingestor.
"""
from .csv_ingestor import CSVIngestor
from .docx_ingestor import DocxIngestor
from .exceptions import (
    InvalidQuoteError,
    QuoteEngineError,
    UnsupportedFileTypeError,
)
from .ingestor import Ingestor
from .ingestor_interface import IngestorInterface
from .pdf_ingestor import PDFIngestor
from .quote_model import QuoteModel
from .text_ingestor import TextIngestor

__all__ = [
    "QuoteModel",
    "IngestorInterface",
    "TextIngestor",
    "DocxIngestor",
    "PDFIngestor",
    "CSVIngestor",
    "Ingestor",
    "QuoteEngineError",
    "UnsupportedFileTypeError",
    "InvalidQuoteError",
]
