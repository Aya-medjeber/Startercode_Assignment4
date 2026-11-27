"""Command-line entry point for the Movie Ticket Booking System.

Installed as the ``movie-booking`` console script (see pyproject.toml).

Usage:
    movie-booking                      # run the built-in demonstration
    movie-booking --title "Dune" --seats 20 --name Sam --age 25 --tickets 2
    python -m movie_booking --version
"""
import argparse
import sys

from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def _print_result(customer, movie, tickets, result):
    status = 'SUCCESS' if result['success'] else 'REJECTED'
    print(f"[{status}] {customer.name} (age {customer.age}) -> {tickets} ticket(s) "
          f"for '{movie.title}': {result['message']} | seats left: {movie.available_seats}")


def run_demo():
    """Demonstrate every business rule of the booking system."""
    system = BookingSystem()
    movie = Movie('The Batman', 20)
    print(f"Movie Ticket Booking System v{__version__}")
    print(f"Movie '{movie.title}' created with {movie.available_seats} seats\n")

    bookings = [
        (Customer('John', 25), 2),    # rule 4: success, seats reduced
        (Customer('Tim', 10), 1),     # rule 1: underage
        (Customer('Sara', 30), 0),    # rule 2: invalid quantity
        (Customer('Mike', 40), 50),   # rule 3: more than available
        (Customer('Anna', 22), 18),   # rule 4: books the remaining seats
        (Customer('Leo', 35), 1),     # rule 5: sold out
    ]
    for customer, tickets in bookings:
        result = system.book_ticket(customer, movie, tickets)
        _print_result(customer, movie, tickets, result)
    print('\nDemo complete.')
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog='movie-booking',
                                     description='Movie Ticket Booking System')
    parser.add_argument('--version', action='version', version=f'%(prog)s {__version__}')
    parser.add_argument('--title', help='movie title')
    parser.add_argument('--seats', type=int, help='available seats for the movie')
    parser.add_argument('--name', default='Customer', help='customer name')
    parser.add_argument('--age', type=int, help='customer age')
    parser.add_argument('--tickets', type=int, help='number of tickets to book')
    args = parser.parse_args(argv)

    single = [args.title, args.seats, args.age, args.tickets]
    if all(v is None for v in single):
        return run_demo()
    if any(v is None for v in single):
        parser.error('--title, --seats, --age and --tickets must be given together')

    movie = Movie(args.title, args.seats)
    customer = Customer(args.name, args.age)
    result = BookingSystem().book_ticket(customer, movie, args.tickets)
    _print_result(customer, movie, args.tickets, result)
    return 0 if result['success'] else 1


if __name__ == '__main__':
    sys.exit(main())
