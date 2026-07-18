"""Ingestor for Microsoft Word (.docx) quote files using python-docx."""
from typing import List

import docx

from .exceptions import InvalidQuoteError, UnsupportedFileTypeError
from .ingestor_interface import IngestorInterface
from .quote_model import QuoteModel


class DocxIngestor(IngestorInterface):
    """Parse ``.docx`` files with the ``python-docx`` third-party library."""

    allowed_extensions = ["docx"]

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Read each non-empty paragraph and convert it to a ``QuoteModel``."""
        if not cls.can_ingest(path):
            raise UnsupportedFileTypeError(path)

        quotes: List[QuoteModel] = []
        document = docx.Document(path)
        for paragraph in document.paragraphs:
            if not paragraph.text.strip():
                continue
            try:
                quotes.append(cls._parse_line(paragraph.text))
            except InvalidQuoteError:
                continue
        return quotes
