"""Application Driver Layer.

Acceptance tests describe *what* the business wants ("a customer books 2
tickets"); this driver knows *how* to make the system do it. Tests never
import Movie, Customer or BookingSystem, and never read the result dict.
If the implementation changes (a new API, a database, a web UI), only this
driver changes; the scenarios stay the same.
"""
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie

# Translate implementation messages into business-level reasons.
_REASONS = {
    "Customer does not meet age requirement": "underage customer",
    "Invalid ticket quantity": "invalid ticket quantity",
    "Not enough seats available": "not enough seats",
    "Movie sold out": "sold out",
}


class BookingDriver:
    """Drives the booking system in business language."""

    def __init__(self):
        self._system = BookingSystem()
        self._movie = None
        self._customer = None
        self._last_result = None

    # ----- Given: arrange -------------------------------------------------
    def a_movie_with_available_seats(self, seats, title="The Batman"):
        """Set up a movie showing with the given number of free seats."""
        self._movie = Movie(title, seats)

    def a_sold_out_movie(self, title="The Batman"):
        """Set up a movie with no seats left."""
        self._movie = Movie(title, 0)

    def a_customer_aged(self, age, name="Test Customer"):
        """Set up the customer who will make the booking."""
        self._customer = Customer(name, age)

    # ----- When: act ------------------------------------------------------
    def book_tickets(self, quantity):
        """The customer tries to book the given number of tickets."""
        self._last_result = self._system.book_ticket(self._customer, self._movie, quantity)

    # ----- Then: observe --------------------------------------------------
    def booking_succeeded(self):
        """True if the last booking was accepted."""
        return bool(self._last_result and self._last_result["success"])

    def rejection_reason(self):
        """Business reason for the last rejection, or None if it succeeded."""
        if self.booking_succeeded():
            return None
        return _REASONS.get(self._last_result["message"], self._last_result["message"])

    def seats_remaining(self):
        """Seats still available for the current movie."""
        return self._movie.available_seats

    def is_sold_out(self):
        """True when no seats are left."""
        return self._movie.available_seats == 0
