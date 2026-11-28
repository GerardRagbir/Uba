# models.py - the classes that describe the things the app is ABOUT
#
# Lesson 11: there are three kinds of user. What they share is written
# once, in User. What makes each one different is written in its own class.
#
#                    User
#                 /   |    \
#          Customer  Driver  Admin
#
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
