"""Ingestor for PDF (.pdf) quote files using the pdftotext CLI utility."""
import os
import subprocess
from typing import List

from .exceptions import InvalidQuoteError, UnsupportedFileTypeError
from .ingestor_interface import IngestorInterface
from .quote_model import QuoteModel


class PDFIngestor(IngestorInterface):
    """Parse ``.pdf`` files by shelling out to the ``pdftotext`` utility.

    A pipeline is created with the :mod:`subprocess` module: the PDF is
    converted to a temporary text file, that text is ingested, and the
    temporary file is always cleaned up afterwards.
    """

    allowed_extensions = ["pdf"]

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Convert the PDF to text with ``pdftotext`` then parse each line."""
        if not cls.can_ingest(path):
            raise UnsupportedFileTypeError(path)

        tmp_path = f"{os.path.splitext(path)[0]}_{os.getpid()}_tmp.txt"
        quotes: List[QuoteModel] = []
        try:
            subprocess.run(
                ["pdftotext", "-layout", path, tmp_path],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            with open(tmp_path, "r", encoding="utf-8") as text_file:
                for line in text_file:
                    if not line.strip():
                        continue
                    try:
                        quotes.append(cls._parse_line(line))
                    except InvalidQuoteError:
                        continue
        except (subprocess.CalledProcessError, FileNotFoundError) as error:
            raise UnsupportedFileTypeError(path) from error
        finally:
            # Always remove the temporary text file.
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
        return quotes
