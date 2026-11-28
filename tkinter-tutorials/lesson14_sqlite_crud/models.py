# models.py - the classes that describe the things the app is ABOUT
#
#                    User                      Booking
#                 /   |    \
#          Customer  Driver  Admin
#
# Lesson 14: the to_line() and extra() methods are GONE. They existed to
# write an object as a line of a text file. That was the model knowing how
# it is stored, which a model should not know. The database class now does
# all of that, and these classes are only about users and bookings.
#
# There is no tkinter here and no storage.


class User:
    """What every kind of user has. Customer, Driver and Admin inherit from this."""

    role = "user"

    def __init__(self, username: str, password: str, name: str):
        self.username = username
        self.password = password
        self.name = name

    def check_password(self, password: str) -> bool:
        return self.password == password

    def describe(self) -> str:
        return self.name + " (" + self.username + "), " + self.role


class Customer(User):
    """Books rides. Has a phone number, so that the driver can call."""

    role = "customer"

    def __init__(self, username: str, password: str, name: str, phone: str):
        super().__init__(username, password, name)
        self.phone = phone

    def describe(self) -> str:
        return super().describe() + ", phone " + self.phone


class Driver(User):
    """Accepts rides and drives them. Has a vehicle, known by its number plate."""

    role = "driver"

    def __init__(self, username: str, password: str, name: str, plate: str):
        super().__init__(username, password, name)
        self.plate = plate

    def describe(self) -> str:
        return super().describe() + ", vehicle " + self.plate


class Admin(User):
    """Looks after the system. Nothing extra to remember."""

    role = "admin"


def make_user(role: str, username: str, password: str, name: str, extra: str) -> User | None:
    # the one place that turns the word "driver" into a Driver object.
    # extra is the phone for a customer and the plate for a driver.
    if role == "customer":
        return Customer(username, password, name, extra)
    if role == "driver":
        return Driver(username, password, name, extra)
    if role == "admin":
        return Admin(username, password, name)
    return None             # a role we do not know


class Booking:
    """One ride: who asked for it, from where to where, on which day, and how far along it is."""

    def __init__(self, booking_id: int, customer: str, pickup: str, destination: str,
                 pickup_date: str, fare: int, status: str = "pending", driver: str = ""):
        self.booking_id = booking_id        # 0 until the database gives it a number
        self.customer = customer            # the customer's username
        self.pickup = pickup
        self.destination = destination
        self.pickup_date = pickup_date      # text, as year-month-day: 2026-12-25
        self.fare = fare                    # whole TT dollars
        self.status = status                # pending, accepted, completed or cancelled
        self.driver = driver                # the driver's username, "" until accepted

    def describe(self) -> str:
        text = ("#" + str(self.booking_id) + "  " + self.pickup_date + "  "
                + self.pickup + " to " + self.destination
                + "  TT$" + str(self.fare) + "  " + self.status)
        if self.driver != "":
            text = text + "  driver " + self.driver
        return text
