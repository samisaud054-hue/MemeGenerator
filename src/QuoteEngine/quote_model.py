"""Definition of the QuoteModel data structure."""


class QuoteModel:
    """A simple value object holding a quote body and its author.

    Attributes:
        body (str): The text of the quote.
        author (str): The person (or pup) credited with the quote.
    """

    def __init__(self, body, author):
        """Initialise the quote with its body text and author."""
        self.body = body
        self.author = author

    def __repr__(self):
        """Return an unambiguous representation for debugging."""
        return f"QuoteModel(body={self.body!r}, author={self.author!r})"

    def __str__(self):
        """Return the display form: \"body\" - author."""
        return f'"{self.body}" - {self.author}'
