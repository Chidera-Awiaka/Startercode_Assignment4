"""Step definitions for booking.feature.

Each step only calls the Application Driver; no booking classes are
imported here, keeping business intent separate from implementation.
"""
import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from drivers.booking_driver import BookingDriver

scenarios("booking.feature")


@pytest.fixture(name="driver")
def fixture_driver():
    """A fresh Application Driver for every scenario."""
    return BookingDriver()


@given(parsers.parse("a movie has {seats:d} available seats"))
def movie_with_seats(driver, seats):
    """Arrange a movie with free seats."""
    driver.a_movie_with_available_seats(seats)


@given("a movie is sold out")
def sold_out_movie(driver):
    """Arrange a movie with no seats."""
    driver.a_sold_out_movie()


@given(parsers.parse("a customer is {age:d} years old"))
def customer_of_age(driver, age):
    """Arrange the customer."""
    driver.a_customer_aged(age)


@when(parsers.parse("the customer books {quantity:d} tickets"))
def customer_books(driver, quantity):
    """Act: attempt the booking."""
    driver.book_tickets(quantity)


@then("the booking is successful")
def booking_successful(driver):
    """Assert the booking was accepted."""
    assert driver.booking_succeeded()


@then(parsers.parse('the booking is rejected because of "{reason}"'))
def booking_rejected(driver, reason):
    """Assert the booking was refused for the expected business reason."""
    assert not driver.booking_succeeded()
    assert driver.rejection_reason() == reason


@then(parsers.parse("{seats:d} seats remain available"))
def seats_remain(driver, seats):
    """Assert the remaining seat count."""
    assert driver.seats_remaining() == seats


@then("the movie is sold out")
def movie_sold_out(driver):
    """Assert no seats are left."""
    assert driver.is_sold_out()
