"""Ingestor for comma-separated (.csv) quote files using pandas."""
from typing import List

import pandas

from .exceptions import UnsupportedFileTypeError
from .ingestor_interface import IngestorInterface
from .quote_model import QuoteModel


class CSVIngestor(IngestorInterface):
    """Parse ``.csv`` files with the ``pandas`` third-party library.

    The CSV is expected to have ``body`` and ``author`` columns.
    """

    allowed_extensions = ["csv"]

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Read the CSV into a DataFrame and build one quote per row."""
        if not cls.can_ingest(path):
            raise UnsupportedFileTypeError(path)

        quotes: List[QuoteModel] = []
        data_frame = pandas.read_csv(path, header=0)
        for _, row in data_frame.iterrows():
            body = str(row["body"]).strip()
            author = str(row["author"]).strip()
            quotes.append(QuoteModel(body, author))
        return quotes
