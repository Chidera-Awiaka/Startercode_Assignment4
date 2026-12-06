"""Unit tests for the booking rules and the CLI."""
from movie_booking.booking_system import BookingSystem
from movie_booking.cli import main
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def test_successful_booking():
    """A valid booking succeeds and reduces seats."""
    movie = Movie("The Batman", 20)
    res = BookingSystem().book_ticket(Customer("John", 25), movie, 2)
    assert res["success"]
    assert movie.available_seats == 18


def test_underage_customer():
    """Customers under 13 are rejected."""
    res = BookingSystem().book_ticket(Customer("Tim", 10), Movie("The Batman", 20), 1)
    assert not res["success"]


def test_zero_tickets_rejected():
    """Quantity must be greater than zero."""
    res = BookingSystem().book_ticket(Customer("Ann", 30), Movie("Up", 5), 0)
    assert res["message"] == "Invalid ticket quantity"


def test_not_enough_seats():
    """Cannot book more than the available seats."""
    movie = Movie("Up", 2)
    res = BookingSystem().book_ticket(Customer("Ann", 30), movie, 3)
    assert res["message"] == "Not enough seats available"
    assert movie.available_seats == 2


def test_sold_out():
    """A sold-out movie rejects bookings."""
    res = BookingSystem().book_ticket(Customer("Ann", 30), Movie("Up", 0), 1)
    assert res["message"] == "Movie sold out"


def test_cli_success(capsys):
    """The installed command books tickets and exits 0."""
    assert main(["--seats", "20", "--age", "25", "--tickets", "2"]) == 0
    assert "Seats remaining: 18" in capsys.readouterr().out


def test_cli_rejection(capsys):
    """The command exits 1 when a booking is rejected."""
    assert main(["--age", "10"]) == 1
    assert "age requirement" in capsys.readouterr().out
