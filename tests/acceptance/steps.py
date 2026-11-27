"""Step definitions: translate Given/When/Then sentences into Application Driver calls.

Steps only talk to the BookingDriver (business intent); they never touch
Movie / Customer / BookingSystem directly.
"""
from tests.acceptance.gherkin import step


# ---------------- Given ----------------
@step('Given', r'a movie has (\d+) available seats')
def given_movie_with_seats(ctx, seats):
    ctx.driver.create_movie('The Batman', int(seats))


@step('Given', r'the movie is sold out')
def given_movie_sold_out(ctx):
    ctx.driver.sell_out_movie()
    assert ctx.driver.seats_remaining() == 0


@step('Given', r'a customer is (\d+) years old')
def given_customer_age(ctx, age):
    ctx.driver.create_customer('Test Customer', int(age))


# ---------------- When ----------------
@step('When', r'the customer books (-?\d+) tickets?')
def when_customer_books(ctx, count):
    ctx.driver.book_tickets(int(count))


# ---------------- Then ----------------
@step('Then', r'the booking is successful')
def then_booking_successful(ctx):
    assert ctx.driver.booking_succeeded(), f'Expected success, got {ctx.driver.result}'


@step('Then', r'the booking is rejected because the customer is underage')
def then_rejected_underage(ctx):
    assert ctx.driver.rejection_matches('underage'), ctx.driver.result


@step('Then', r'the booking is rejected because of an invalid quantity')
def then_rejected_invalid_quantity(ctx):
    assert ctx.driver.rejection_matches('invalid quantity'), ctx.driver.result


@step('Then', r'the booking is rejected because there are not enough seats')
def then_rejected_not_enough_seats(ctx):
    assert ctx.driver.rejection_matches('not enough seats'), ctx.driver.result


@step('Then', r'the booking is rejected because the movie is sold out')
def then_rejected_sold_out(ctx):
    assert ctx.driver.rejection_matches('sold out'), ctx.driver.result


@step('Then', r'(\d+) tickets? (?:is|are) confirmed')
def then_tickets_confirmed(ctx, count):
    assert ctx.driver.tickets_booked() == int(count)


@step('Then', r'(\d+) seats? remains? available')
def then_seats_remain(ctx, seats):
    assert ctx.driver.seats_remaining() == int(seats), \
        f'Expected {seats} seats, found {ctx.driver.seats_remaining()}'
