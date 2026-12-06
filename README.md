# Movie Ticket Booking System

CSCN73010 Assignment 4 – packaging and automated acceptance testing.

## Business rules
1. Customers must be at least 13 years old to book tickets.
2. Ticket quantity must be greater than zero.
3. Customers cannot book more tickets than available seats.
4. Successful bookings reduce the available seat count.
5. Sold-out movies cannot accept additional bookings.

## Build the package
```bash
python -m pip install --upgrade build
python -m build            # creates dist/*.tar.gz and dist/*.whl
```

## Install in a clean environment and run
```bash
python -m venv clean-env
clean-env\Scripts\activate          # Windows  (source clean-env/bin/activate on macOS/Linux)
pip install dist/movie_booking_system-1.0.0-py3-none-any.whl
movie-booking --movie "Dune" --seats 20 --name Chidera --age 25 --tickets 2
```

## Run the tests
```bash
pip install -e ".[test]"
pytest -v      # unit tests + Given/When/Then acceptance tests
```

Acceptance scenarios live in `tests/acceptance/features/booking.feature`; the
Application Driver Layer is `drivers/booking_driver.py`.
