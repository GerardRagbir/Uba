# ============================================================
# STOP 17 of 18 - from diagrams to code
# You came from: lesson16_safe_bookings      Next stop: lesson18_map_view
# ============================================================
# Run with: python main.py     (python3 main.py on Mac and Linux)
# Read README.md first, with its three diagrams. Then read this file with
# the diagrams beside it.
#
# This is NOT the app. It is the three diagrams of the README turned into
# the smallest program that could be written from them: no window, no
# database, about a hundred lines. It is what you should be able to write
# on the first day of a project, before any screen exists.

from datetime import date, datetime


# ============================================================
# 1. THE CLASS DIAGRAM, box by box
# ============================================================
# Each box in the diagram is one class. The top part of a box (the
# attributes) becomes the self. lines of __init__. The bottom part (the
# operations) becomes the methods. A hollow arrow becomes the brackets
# after the class name.

class User:                                             # box: User
    role = "user"

    def __init__(self, username: str, password: str, name: str):
        self.username = username                        # + username: str
        self.password = password                        # + password: str
        self.name = name                                # + name: str

    def check_password(self, password: str) -> bool:    # + check_password(password): bool
        return self.password == password

    def describe(self) -> str:                          # + describe(): str
        return self.name + " (" + self.username + "), " + self.role


class Customer(User):                                   # arrow: Customer --|> User
    role = "customer"

    def __init__(self, username: str, password: str, name: str, phone: str):
        super().__init__(username, password, name)
        self.phone = phone                              # + phone: str


class Driver(User):                                     # arrow: Driver --|> User
    role = "driver"

    def __init__(self, username: str, password: str, name: str, plate: str):
        super().__init__(username, password, name)
        self.plate = plate                              # + plate: str


class Booking:                                          # box: Booking
    def __init__(self, booking_id: int, customer: str, pickup: str, destination: str,
                 pickup_date: str, pickup_time: str, fare: int):
        self.booking_id = booking_id
        # NOTICE: the LINE between Booking and Customer in the diagram
        # ("a customer makes many bookings") becomes this attribute. A
        # line between two boxes is always stored somewhere, as a
        # username here and as a foreign key in the database.
        self.customer = customer
        self.pickup = pickup
        self.destination = destination
        self.pickup_date = pickup_date
        self.pickup_time = pickup_time
        self.fare = fare
        self.status = "pending"                         # the first state in the state diagram
        self.driver = ""                                # the line to Driver: "0..1", none yet

    def describe(self) -> str:
        return ("#" + str(self.booking_id) + "  " + self.pickup_date + " " + self.pickup_time
                + "  " + self.pickup + " to " + self.destination + "  TT$" + str(self.fare)
                + "  " + self.status + "  " + self.driver)


FARES = {"Port of Spain": 60, "San Fernando": 120, "Chaguanas": 80, "Arima": 90}


# ============================================================
# 2. THE ACTIVITY DIAGRAM "Book a ride", shape by shape
# ============================================================
# Each rounded box (an action) becomes a line or two of code. Each
# diamond (a decision) becomes an "if". The arrow out of a diamond that
# leads to "show the problem" becomes an early return. The letters in the
# comments match the letters on the diagram in the README.

def book_a_ride(customer: Customer, pickup: str, destination: str, pickup_date: str,
                pickup_time: str, bookings: list) -> str:
    # (A) the customer chooses pickup, destination, date and time
    #     -> they arrive as the parameters of this function

    # (B) diamond: are the two places different?
    if pickup == destination:
        return "The pickup and the destination are the same place."

    # (C) diamond: is the date a real one, and not in the past?
    try:
        day = datetime.strptime(pickup_date, "%Y-%m-%d").date()
    except ValueError:
        return "Please write the date as year-month-day."
    if day < date.today():
        return "That date has already passed."

    # (D) diamond: does the customer already have a ride at that time?
    for other in bookings:
        if (other.customer == customer.username and other.pickup_date == pickup_date
                and other.pickup_time == pickup_time and other.status in ("pending", "accepted")):
            return "You already have a ride booked for that date and time."

    # (E) action: work out the fare
    fare = FARES[destination]

    # (F) action: save the booking as pending
    booking = Booking(len(bookings) + 1, customer.username, pickup, destination,
                      pickup_date, pickup_time, fare)
    bookings.append(booking)

    # (G) action: show the booking. "" means there was no problem.
    return ""


# ============================================================
# 3. THE USE CASE DIAGRAM, played out with objects
# ============================================================
# Each stick figure (an actor) is an OBJECT of one of the classes. Each
# oval (a use case) is something we can now make happen.

if __name__ == "__main__":
    # the actors
    gerard = Customer("gerard", "pax123", "Gerard Ragbir", "868-555-0142")
    kwame = Driver("kwame", "drive123", "Kwame Joseph", "HDK 2210")

    # NOTICE: one class, two objects. The class diagram shows ONE box
    # called Booking. While the program runs there may be thousands of
    # Booking objects, each with its own values.
    bookings = []

    print(gerard.describe())
    print(kwame.describe())
    print()

    # use case: Book a ride. Each call is one walk through the activity
    # diagram, and each takes a different way out.
    print("same place twice:  ", book_a_ride(gerard, "Arima", "Arima", "2030-01-01", "09:00", bookings))
    print("a date that is not:", book_a_ride(gerard, "Arima", "Chaguanas", "2030-02-30", "09:00", bookings))
    print("a good booking:    ", repr(book_a_ride(gerard, "Arima", "Chaguanas", "2030-01-01", "09:00", bookings)))
    print("the same again:    ", book_a_ride(gerard, "Arima", "San Fernando", "2030-01-01", "09:00", bookings))
    print()

    # use case: Accept a ride. One arrow of the state diagram.
    booking = bookings[0]
    if booking.status == "pending":
        booking.status = "accepted"
        booking.driver = kwame.username

    for booking in bookings:
        print(booking.describe())

# TRY: the activity diagram in the README has seven shapes, lettered A to
#      G. Find each letter in book_a_ride. Is there any line of the
#      function that is not on the diagram?
# TRY: add the Admin box from the class diagram. It is three lines.
# TRY: draw the activity diagram for "Accept a ride" on paper first, with
#      its decisions. Then write accept_a_ride(driver, booking) -> str
#      from your drawing, and use it in place of the "if" above.
