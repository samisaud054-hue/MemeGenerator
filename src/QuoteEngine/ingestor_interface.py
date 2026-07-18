"""Abstract base class that every concrete ingestor must realise."""
from abc import ABC, abstractmethod
from typing import List

from .exceptions import InvalidQuoteError
from .quote_model import QuoteModel


class IngestorInterface(ABC):
    """Strategy interface for parsing a file into ``QuoteModel`` objects.

    Concrete ingestors declare which file extensions they support by
    overriding the ``allowed_extensions`` class variable. The shared
    ``can_ingest`` classmethod and ``_parse_line`` helper live here so the
    logic is written once (DRY) and reused by every subclass.
    """

    allowed_extensions: List[str] = []

    @classmethod
    def can_ingest(cls, path: str) -> bool:
        """Return True when this ingestor can handle the given file path."""
        extension = path.rsplit(".", 1)[-1].lower() if "." in path else ""
        return extension in cls.allowed_extensions

    @staticmethod
    def _parse_line(line: str) -> QuoteModel:
        """Turn a single 'body - author' line into a ``QuoteModel``.

        Shared by the text, docx and pdf ingestors, whose files all store
        one quote per line in the 'body - author' format.
        """
        cleaned = line.strip().strip('﻿').strip('"').strip()
        if not cleaned:
            raise InvalidQuoteError(line)
        if " - " not in cleaned:
            raise InvalidQuoteError(line)
        body, author = cleaned.rsplit(" - ", 1)
        body = body.strip().strip('"').strip()
        author = author.strip()
        if not body or not author:
            raise InvalidQuoteError(line)
        return QuoteModel(body, author)

    @classmethod
    @abstractmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse the file at ``path`` into a list of ``QuoteModel`` objects.

        Concrete subclasses must implement this method.
        """
