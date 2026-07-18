"""Unit tests for the QuoteEngine package."""
import os
import sys
import unittest

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")
)

from QuoteEngine import (  # noqa: E402
    CSVIngestor,
    DocxIngestor,
    Ingestor,
    IngestorInterface,
    InvalidQuoteError,
    PDFIngestor,
    QuoteModel,
    TextIngestor,
    UnsupportedFileTypeError,
)

DATA = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "src", "_data",
)


class TestQuoteModel(unittest.TestCase):
    """Tests for the QuoteModel value object."""

    def test_str_format(self):
        """__str__ renders as '"body" - author'."""
        quote = QuoteModel("Good boy", "Xander")
        self.assertEqual(str(quote), '"Good boy" - Xander')

    def test_repr(self):
        """__repr__ exposes both fields."""
        quote = QuoteModel("Good boy", "Xander")
        self.assertIn("Good boy", repr(quote))
        self.assertIn("Xander", repr(quote))


class TestCanIngest(unittest.TestCase):
    """Tests for the shared can_ingest classmethod."""

    def test_extension_matching(self):
        """Each ingestor only accepts its own extension."""
        self.assertTrue(TextIngestor.can_ingest("a.txt"))
        self.assertFalse(TextIngestor.can_ingest("a.pdf"))
        self.assertTrue(DocxIngestor.can_ingest("a.docx"))
        self.assertTrue(PDFIngestor.can_ingest("a.PDF"))
        self.assertTrue(CSVIngestor.can_ingest("a.csv"))

    def test_interface_is_abstract(self):
        """IngestorInterface cannot be instantiated directly."""
        with self.assertRaises(TypeError):
            IngestorInterface()


class TestIngestors(unittest.TestCase):
    """Tests that each concrete ingestor returns valid QuoteModels."""

    def _assert_valid(self, quotes):
        self.assertGreater(len(quotes), 0)
        for quote in quotes:
            self.assertIsInstance(quote, QuoteModel)
            self.assertTrue(quote.body)
            self.assertTrue(quote.author)

    def test_text(self):
        """TextIngestor parses a .txt file."""
        self._assert_valid(
            TextIngestor.parse(os.path.join(DATA, "DogQuotes", "DogQuotesTXT.txt"))
        )

    def test_docx(self):
        """DocxIngestor parses a .docx file."""
        self._assert_valid(
            DocxIngestor.parse(os.path.join(DATA, "DogQuotes", "DogQuotesDOCX.docx"))
        )

    def test_pdf(self):
        """PDFIngestor parses a .pdf file."""
        self._assert_valid(
            PDFIngestor.parse(os.path.join(DATA, "DogQuotes", "DogQuotesPDF.pdf"))
        )

    def test_csv(self):
        """CSVIngestor parses a .csv file."""
        self._assert_valid(
            CSVIngestor.parse(os.path.join(DATA, "DogQuotes", "DogQuotesCSV.csv"))
        )

    def test_facade_dispatch(self):
        """The Ingestor facade parses every supported type."""
        for name in ("DogQuotesTXT.txt", "DogQuotesDOCX.docx",
                     "DogQuotesPDF.pdf", "DogQuotesCSV.csv"):
            self._assert_valid(
                Ingestor.parse(os.path.join(DATA, "DogQuotes", name))
            )


class TestExceptions(unittest.TestCase):
    """Tests for the custom exception behaviour."""

    def test_unsupported_type(self):
        """Unsupported types raise UnsupportedFileTypeError."""
        with self.assertRaises(UnsupportedFileTypeError):
            Ingestor.parse("quotes.xml")

    def test_wrong_ingestor(self):
        """Passing a mismatched file to a specific ingestor raises."""
        with self.assertRaises(UnsupportedFileTypeError):
            TextIngestor.parse("quotes.pdf")

    def test_parse_line_bad_input(self):
        """A line without a separator raises InvalidQuoteError."""
        with self.assertRaises(InvalidQuoteError):
            IngestorInterface._parse_line("no separator here")


if __name__ == "__main__":
    unittest.main()
