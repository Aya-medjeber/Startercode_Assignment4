"""Application Driver Layer.

The acceptance tests describe *what* the business wants ("a customer is 25
years old", "the booking is rejected because the movie is sold out").  This
driver translates that business intent into *how* the application is actually
used (constructing Movie / Customer objects, calling BookingSystem.book_ticket
and reading its result dictionary).

If the implementation changes (e.g. the result dict keys, the class
constructors, or booking moves behind a REST API), only this file changes;
the Given/When/Then scenarios stay exactly the same.
"""
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie

# Maps business-level reasons used in the scenarios to the application's messages.
REJECTION_REASONS = {
    'underage': 'Customer does not meet age requirement',
    'invalid quantity': 'Invalid ticket quantity',
    'not enough seats': 'Not enough seats available',
    'sold out': 'Movie sold out',
}


class BookingDriver:
    """Business-intent API used by the acceptance test steps."""

    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    # ---- Given ---------------------------------------------------------
    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)
        return self.movie

    def create_customer(self, name, age):
        self.customer = Customer(name, age)
        return self.customer

    def sell_out_movie(self):
        """Put the current movie into a sold-out state through a real booking."""
        if self.movie.available_seats > 0:
            buyer = Customer('Earlier Buyer', 30)
            self.system.book_ticket(buyer, self.movie, self.movie.available_seats)

    # ---- When ----------------------------------------------------------
    def book_tickets(self, count):
        self.result = self.system.book_ticket(self.customer, self.movie, count)
        return self.result

    # ---- Then ----------------------------------------------------------
    def booking_succeeded(self):
        return bool(self.result and self.result['success'])

    def booking_rejected(self):
        return self.result is not None and not self.result['success']

    def rejection_matches(self, reason):
        expected = REJECTION_REASONS[reason]
        return self.booking_rejected() and self.result['message'] == expected

    def tickets_booked(self):
        return self.result.get('tickets', 0) if self.result else 0

    def seats_remaining(self):
        return self.movie.available_seats
