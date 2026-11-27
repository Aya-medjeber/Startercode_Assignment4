# Acceptance Scenarios – Movie Ticket Booking

The executable version of these scenarios lives in `features/movie_booking.feature`
and is run automatically by `pytest` (`test_acceptance.py`).

| # | Scenario | Type | Business rule |
|---|----------|------|---------------|
| 1 | Successful booking reduces available seats | Success | 4 |
| 2 | Customer who is exactly 13 years old can book | Success | 1 (boundary) |
| 3 | Booking all remaining seats sells out the movie | Success | 3, 4 |
| 4 | Underage customer cannot book tickets | Failure | 1 |
| 5 | Booking zero tickets is rejected | Failure | 2 |
| 6 | Booking a negative number of tickets is rejected | Failure | 2 |
| 7 | Booking more tickets than available seats is rejected | Failure | 3 |
| 8 | Sold-out movie cannot accept additional bookings | Failure | 5 |

```gherkin
Feature: Movie Ticket Booking

Scenario: Successful booking reduces available seats
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books 2 tickets
  Then the booking is successful
  And 2 tickets are confirmed
  And 18 seats remain available

Scenario: Customer who is exactly 13 years old can book
  Given a movie has 10 available seats
  And a customer is 13 years old
  When the customer books 1 tickets
  Then the booking is successful
  And 9 seats remain available

Scenario: Booking all remaining seats sells out the movie
  Given a movie has 5 available seats
  And a customer is 30 years old
  When the customer books 5 tickets
  Then the booking is successful
  And 0 seats remain available

Scenario: Underage customer cannot book tickets
  Given a movie has 20 available seats
  And a customer is 12 years old
  When the customer books 2 tickets
  Then the booking is rejected because the customer is underage
  And 20 seats remain available

Scenario: Booking zero tickets is rejected
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books 0 tickets
  Then the booking is rejected because of an invalid quantity
  And 20 seats remain available

Scenario: Booking a negative number of tickets is rejected
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books -3 tickets
  Then the booking is rejected because of an invalid quantity
  And 20 seats remain available

Scenario: Booking more tickets than available seats is rejected
  Given a movie has 3 available seats
  And a customer is 25 years old
  When the customer books 4 tickets
  Then the booking is rejected because there are not enough seats
  And 3 seats remain available

Scenario: Sold-out movie cannot accept additional bookings
  Given a movie has 10 available seats
  And the movie is sold out
  And a customer is 25 years old
  When the customer books 1 tickets
  Then the booking is rejected because the movie is sold out
  And 0 seats remain available
```
