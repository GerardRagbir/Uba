# models.py - the classes that describe the things the app is ABOUT
#
#                    User                      Booking
#                 /   |    \
#          Customer  Driver  Admin
#
# Lesson 12: Booking is new, at the bottom of this file.
# There is no tkinter here and no file handling.


class User:
    """What every kind of user has. Customer, Driver and Admin inherit from this."""

    # NOTICE: a class attribute, like the ones in Style. Every Customer has
    # the same role, so it belongs to the class, not to each object. Each
    # child class below replaces it with its own word.
    role = "user"

    def __init__(self, username: str, password: str, name: str):
        self.username = username
        self.password = password
        self.name = name

    def check_password(self, password: str) -> bool:
        return self.password == password

    # NOTICE: each kind of user has ONE extra piece of information: a phone
    # for a customer, a plate for a driver, nothing for an admin. extra()
    # gives it back as text, whichever it is. The parent's answer is
    # "nothing", and the children replace it.
    def extra(self) -> str:
        return ""

    def to_line(self) -> str:
        # NOTICE: this method is written once and works for all three
        # kinds. self.role and self.extra() give the right answer for
        # whichever object it is running for.
        return (self.role + "|" + self.username + "|" + self.password + "|"
                + self.name + "|" + self.extra())

    # NOTICE: describe RETURNS text. It does not print. So a label, a list
    # and a console app can all use it. (The show() methods of uba-basic
    # printed, and uba-tkinter could not reuse them.)
    def describe(self) -> str:
        return self.name + " (" + self.username + "), " + self.role


class Customer(User):
    """Books rides. Has a phone number, so that the driver can call."""

    role = "customer"

    def __init__(self, username: str, password: str, name: str, phone: str):
        # let User set up the three things every user has...
        super().__init__(username, password, name)
        # ...then add the one thing only a customer has
        self.phone = phone

    def extra(self) -> str:
        return self.phone

    def describe(self) -> str:
        # the parent's description, with our own part added on the end
        return super().describe() + ", phone " + self.phone


class Driver(User):
    """Accepts rides and drives them. Has a vehicle, known by its number plate."""

    role = "driver"

    def __init__(self, username: str, password: str, name: str, plate: str):
        super().__init__(username, password, name)
        self.plate = plate

    def extra(self) -> str:
        return self.plate

    def describe(self) -> str:
        return super().describe() + ", vehicle " + self.plate


class Admin(User):
    """Looks after the system. Nothing extra to remember."""

    # NOTICE: the whole class is one line. An Admin is a User with a
    # different role. It needs no __init__ of its own: it uses User's.
    role = "admin"


# NOTICE: a function, not a method. It is the one place that turns the
# word "driver" into a Driver object. The file store uses it when reading
# a line, and the register page uses it when making a new account.
def make_user(role: str, username: str, password: str, name: str, extra: str) -> User | None:
    if role == "customer":
        return Customer(username, password, name, extra)
    if role == "driver":
        return Driver(username, password, name, extra)
    if role == "admin":
        return Admin(username, password, name)
    return None             # a role we do not know


class Booking:
    """One ride: who asked for it, from where to where, on which day, and how far along it is."""

    # NOTICE: a booking does not hold a Customer object or a Driver
    # object. It holds their USERNAMES, as text. A username is enough to
    # look the person up when we need them, and it is something that can
    # be written in a file. This is how one stored thing points at
    # another, and you will meet it again in the database as a "key".
    def __init__(self, booking_id: int, customer: str, pickup: str, destination: str,
                 pickup_date: str, fare: int, status: str = "pending", driver: str = ""):
        self.booking_id = booking_id        # 0 until the store gives it a number
        self.customer = customer            # the customer's username
        self.pickup = pickup
        self.destination = destination
        self.pickup_date = pickup_date      # text, as year-month-day: 2026-12-25
        self.fare = fare                    # whole TT dollars
        self.status = status                # pending, accepted, completed or cancelled
        self.driver = driver                # the driver's username, "" until accepted

    def to_line(self) -> str:
        # NOTICE: the two numbers are turned into text for the file with
        # str(). The store turns them back with int() when it reads.
        return (str(self.booking_id) + "|" + self.customer + "|" + self.pickup + "|"
                + self.destination + "|" + self.pickup_date + "|" + str(self.fare) + "|"
                + self.status + "|" + self.driver)

    def describe(self) -> str:
        text = ("#" + str(self.booking_id) + "  " + self.pickup_date + "  "
                + self.pickup + " to " + self.destination
                + "  TT$" + str(self.fare) + "  " + self.status)
        if self.driver != "":
            text = text + "  driver " + self.driver
        return text
