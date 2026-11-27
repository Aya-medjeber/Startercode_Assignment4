# Movie Ticket Booking System

CSCN73010 – Software Quality III: Build and Release – Assignment 4.

A small Python application that books movie tickets while enforcing these business rules:

1. Customers must be at least 13 years old to book tickets.
2. Ticket quantity must be greater than zero.
3. Customers cannot book more tickets than available seats.
4. Successful bookings reduce the available seat count.
5. Sold-out movies cannot accept additional bookings.

## Project structure

```
pyproject.toml                  # packaging configuration
src/movie_booking/              # the distributable package
    movie.py  customer.py  booking_system.py
    cli.py  __main__.py         # `movie-booking` console entry point
drivers/booking_driver.py       # Application Driver Layer (used by acceptance tests)
tests/unit/                     # unit tests
tests/acceptance/
    features/movie_booking.feature   # Given/When/Then scenarios
    gherkin.py                       # tiny Gherkin parser/runner
    steps.py                         # step definitions -> driver calls
    test_acceptance.py               # pytest entry point
docs/PACKAGING.md               # every packaging command, explained
```

## Quick start

```bash
python -m pip install build pytest
python -m build                 # -> dist/*.tar.gz and dist/*.whl
python -m pytest                # unit + acceptance tests
```

Install and run (see `docs/PACKAGING.md` for the full clean-environment walkthrough):

```bash
python -m venv clean_env
clean_env\Scripts\activate      # Linux/macOS: source clean_env/bin/activate
pip install dist/movie_booking_system-1.0.0-py3-none-any.whl
movie-booking
```
