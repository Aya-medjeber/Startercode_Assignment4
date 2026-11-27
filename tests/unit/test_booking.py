from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


def test_successful_booking():
    res = BookingSystem().book_ticket(Customer('John', 25), Movie('The Batman', 20), 2)
    assert res['success']


def test_underage_customer():
    res = BookingSystem().book_ticket(Customer('Tim', 10), Movie('The Batman', 20), 1)
    assert not res['success']


def test_seats_reduced_after_booking():
    movie = Movie('The Batman', 20)
    BookingSystem().book_ticket(Customer('John', 25), movie, 3)
    assert movie.available_seats == 17


def test_zero_tickets_rejected():
    res = BookingSystem().book_ticket(Customer('John', 25), Movie('The Batman', 20), 0)
    assert res['message'] == 'Invalid ticket quantity'


def test_not_enough_seats():
    res = BookingSystem().book_ticket(Customer('John', 25), Movie('The Batman', 2), 3)
    assert res['message'] == 'Not enough seats available'


def test_sold_out():
    res = BookingSystem().book_ticket(Customer('John', 25), Movie('The Batman', 0), 1)
    assert res['message'] == 'Movie sold out'
