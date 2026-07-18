"""Custom exception classes for the Quote Engine package."""


class QuoteEngineError(Exception):
    """Base class for all Quote Engine errors."""


class UnsupportedFileTypeError(QuoteEngineError):
    """Raised when no ingestor can parse the requested file type."""

    def __init__(self, path):
        """Store the offending path and build a human-readable message."""
        self.path = path
        super().__init__(
            f"Cannot ingest '{path}': the file type is not supported. "
            f"Supported types are: .txt, .docx, .pdf and .csv."
        )


class InvalidQuoteError(QuoteEngineError):
    """Raised when a line cannot be parsed into a body and author."""

    def __init__(self, line):
        """Store the offending line and build a human-readable message."""
        self.line = line
        super().__init__(
            f"Could not parse a quote from: {line!r}. "
            f"Expected the format 'body - author'."
        )
