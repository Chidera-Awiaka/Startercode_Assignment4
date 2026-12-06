"""Movie model."""


class Movie:  # pylint: disable=too-few-public-methods
    """A movie showing with a number of available seats."""

    def __init__(self, title, seats):
        self.title = title
        self.available_seats = seats
