"""Ingestor for plain-text (.txt) quote files using the native file API."""
from typing import List

from .exceptions import InvalidQuoteError, UnsupportedFileTypeError
from .ingestor_interface import IngestorInterface
from .quote_model import QuoteModel


class TextIngestor(IngestorInterface):
    """Parse ``.txt`` files with only the Python standard library."""

    allowed_extensions = ["txt"]

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Read each non-empty line and convert it to a ``QuoteModel``."""
        if not cls.can_ingest(path):
            raise UnsupportedFileTypeError(path)

        quotes: List[QuoteModel] = []
        with open(path, "r", encoding="utf-8-sig") as text_file:
            for line in text_file:
                if not line.strip():
                    continue
                try:
                    quotes.append(cls._parse_line(line))
                except InvalidQuoteError:
                    # Skip malformed lines but keep ingesting the rest.
                    continue
        return quotes
