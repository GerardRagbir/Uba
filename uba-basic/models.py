# ============================================================
# STOP 2 of 4 - models.py - the classes (objects) used in the app
# You came from: the data folder      Next stop: storage.py
# ============================================================
# NOTICE: there is no input() and no open() anywhere in this file. These
# classes only describe what a user, a vehicle, a destination and a
# booking ARE. Asking questions and reading files happen elsewhere.
#
# NOTICE: every class here has the same two methods:
#     to_line()   the object written as one line of text, for its file
#     show()      the object printed for a person to read
# Compare to_line() in each class with a line in the matching data file.


class User:
    """Base class. Pax, Driver and Admin all inherit from this."""

    def __init__(self, username, password, name):
        self.username = username
        self.password = password
        self.name = name
        # each child class replaces this with its own word. The role is how
        # the rest of the app tells the three kinds of user apart.
        self.role = "user"

    def check_password(self, password):
        # NOTICE: written once here, and Pax, Driver and Admin all get it.
        # == gives True or False, so that is what this method returns.
        return self.password == password

    def to_line(self):
        # one line of text for the users file
        return self.role + "|" + self.username + "|" + self.password + "|" + self.name

    def show(self):
        print(self.role.upper() + " - " + self.name + " (" + self.username + ")")


class Pax(User):
    """A passenger. Has a phone number so the driver can call."""

    def __init__(self, username, password, name, phone):
        # NOTICE: super() means "my parent, User". User sets up the three
        # attributes every user has, then we add the ones only a Pax has.
        super().__init__(username, password, name)
        self.role = "pax"
        self.phone = phone

    def to_line(self):
        # NOTICE: the parent builds the first four fields and we add one
        # more to the end. This is why a pax line in users.txt is longer
        # than an admin line.
        return super().to_line() + "|" + self.phone

    def show(self):
        super().show()
        print("   Phone: " + self.phone)


class Driver(User):
    """A driver. Has a driver's permit number."""

    def __init__(self, username, password, name, permit_no):
        super().__init__(username, password, name)
        self.role = "driver"
        self.permit_no = permit_no

    def to_line(self):
        return super().to_line() + "|" + self.permit_no

    def show(self):
        super().show()
        print("   Permit: " + self.permit_no)


class Admin(User):
    """An admin. Nothing extra to store, but gets the admin menu."""

    def __init__(self, username, password, name):
        super().__init__(username, password, name)
        self.role = "admin"

    # NOTICE: no to_line() and no show() here, yet an Admin can do both.
    # When a class does not have a method, Python uses the parent's.


class Vehicle:
    def __init__(self, plate, make, model, seats, driver_username):
        self.plate = plate
        self.make = make
        self.model = model
        self.seats = seats
        # NOTICE: not a whole Driver object, only the driver's username.
        # main.py uses it to look the driver up when it needs to.
        self.driver_username = driver_username

    def to_line(self):
        # seats is a number, and + only joins text to text, so str() first
        return (self.plate + "|" + self.make + "|" + self.model + "|"
                + str(self.seats) + "|" + self.driver_username)

    def show(self):
        print(self.plate + " - " + self.make + " " + self.model
              + ", " + str(self.seats) + " seats, driver: " + self.driver_username)


class Destination:
    def __init__(self, name, fare):
        self.name = name
        self.fare = fare  # flat fare in TT dollars

    def to_line(self):
        return self.name + "|" + str(self.fare)

    def show(self):
        print(self.name + " - TT$" + str(self.fare))


class Booking:
    def __init__(self, booking_id, pax_username, pickup, destination, fare, status, driver_username):
        self.booking_id = booking_id
        self.pax_username = pax_username
        self.pickup = pickup
        self.destination = destination
        self.fare = fare
        self.status = status  # pending, accepted, completed or cancelled
        self.driver_username = driver_username  # "none" until a driver accepts

    def to_line(self):
        return (str(self.booking_id) + "|" + self.pax_username + "|" + self.pickup + "|"
                + self.destination + "|" + str(self.fare) + "|" + self.status + "|"
                + self.driver_username)

    def show(self):
        print("Booking #" + str(self.booking_id) + ": " + self.pickup + " -> " + self.destination
              + ", TT$" + str(self.fare) + ", " + self.status
              + ", pax: " + self.pax_username + ", driver: " + self.driver_username)

# TRY: change show() in Driver so that it prints the name in capitals. Log in
#      as admin and view the users. Which lines changed, and which did not?
# TRY: delete the whole show() method from Pax and view the users again.
#      The app still works. Whose show() is a passenger using now?
