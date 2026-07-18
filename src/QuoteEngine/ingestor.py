"""Unified Ingestor that delegates to the correct concrete ingestor."""
from typing import List

from .csv_ingestor import CSVIngestor
from .docx_ingestor import DocxIngestor
from .exceptions import UnsupportedFileTypeError
from .ingestor_interface import IngestorInterface
from .pdf_ingestor import PDFIngestor
from .quote_model import QuoteModel
from .text_ingestor import TextIngestor


class Ingestor(IngestorInterface):
    """Facade encapsulating every concrete ingestor.

    This provides a single entry point to parse any supported file type.
    It selects the first registered ingestor whose ``can_ingest`` returns
    ``True`` for the given path.
    """

    ingestors = [TextIngestor, DocxIngestor, PDFIngestor, CSVIngestor]

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Dispatch parsing to the ingestor that supports ``path``."""
        for ingestor in cls.ingestors:
            if ingestor.can_ingest(path):
                return ingestor.parse(path)
        raise UnsupportedFileTypeError(path)
