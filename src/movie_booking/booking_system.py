"""Booking rules for the Movie Ticket Booking System."""

MINIMUM_AGE = 13


class BookingSystem:  # pylint: disable=too-few-public-methods
    """Applies the business rules and books tickets."""

    def book_ticket(self, customer, movie, tickets):
        """Book tickets for a customer.

        Returns a dict with 'success', 'message' and, on success, 'tickets'.
        Rules: age >= 13, quantity > 0, not sold out, enough seats.
        A successful booking reduces the movie's available seats.
        """
        if customer.age < MINIMUM_AGE:
            return {"success": False, "message": "Customer does not meet age requirement"}
        if tickets <= 0:
            return {"success": False, "message": "Invalid ticket quantity"}
        if movie.available_seats == 0:
            return {"success": False, "message": "Movie sold out"}
        if movie.available_seats < tickets:
            return {"success": False, "message": "Not enough seats available"}
        movie.available_seats -= tickets
        return {"success": True, "message": "Booking successful", "tickets": tickets}
