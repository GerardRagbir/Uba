# ============================================================
# STOP 3 of 4 - storage.py - reads and writes the text files
# You came from: models.py            Next stop: main.py
# ============================================================
# Each line in a file is one object, with the fields separated by |
# When we move to sqlite3 later, only this file should need to change.
#
# NOTICE: this file is the opposite of to_line() in models.py.
#     to_line()     turns an object into a line of text
#     load_...()    turns a line of text back into an object
# Everything saved must be able to make the round trip.
#
# NOTICE: there is no input() and no print() in this file. It never talks
# to the user. It only moves data between the files and the lists.

import os

from models import Pax, Driver, Admin, Vehicle, Destination, Booking

# the data folder sits next to this file, so the app works from any folder
DATA_FOLDER = os.path.join(os.path.dirname(__file__), "data")

USERS_FILE = "users.txt"
VEHICLES_FILE = "vehicles.txt"
DESTINATIONS_FILE = "destinations.txt"
BOOKINGS_FILE = "bookings.txt"


def read_lines(filename):
    path = os.path.join(DATA_FOLDER, filename)
    file = open(path, "a")  # "a" creates the file if it is not there yet
    file.close()

    # "r" opens the file for reading. Blank lines are skipped, and strip()
    # removes the invisible "new line" character from the end of each line.
    lines = []
    file = open(path, "r")
    for line in file:
        line = line.strip()
        if line != "":
            lines.append(line)
    file.close()
    return lines


def write_lines(filename, lines):
    path = os.path.join(DATA_FOLDER, filename)
    # NOTICE: "w" wipes the file and starts it again from empty, so we must
    # always write the WHOLE list, never only the one thing that changed.
    file = open(path, "w")
    for line in lines:
        file.write(line + "\n")
    file.close()


def save_all(filename, objects):
    # every class has a to_line() method, so this works for all of them
    lines = []
    for item in objects:
        lines.append(item.to_line())
    write_lines(filename, lines)


def load_users():
    users = []
    for line in read_lines(USERS_FILE):
        # split cuts the line at every | and gives back a list of the pieces:
        # "pax|gerard|pax123|Gerard Ragbir|868-555-0142" becomes
        # ["pax", "gerard", "pax123", "Gerard Ragbir", "868-555-0142"]
        parts = line.split("|")

        # NOTICE: the first piece says which class to build. Three different
        # classes go into the one users list, because they are all Users.
        role = parts[0]
        if role == "pax":
            users.append(Pax(parts[1], parts[2], parts[3], parts[4]))
        elif role == "driver":
            users.append(Driver(parts[1], parts[2], parts[3], parts[4]))
        elif role == "admin":
            users.append(Admin(parts[1], parts[2], parts[3]))
    return users


def load_vehicles():
    vehicles = []
    for line in read_lines(VEHICLES_FILE):
        parts = line.split("|")
        # NOTICE: everything read from a file is text. Seats must be a
        # number, so int() converts it. to_line() used str() to go the
        # other way.
        vehicles.append(Vehicle(parts[0], parts[1], parts[2], int(parts[3]), parts[4]))
    return vehicles


def load_destinations():
    destinations = []
    for line in read_lines(DESTINATIONS_FILE):
        parts = line.split("|")
        destinations.append(Destination(parts[0], int(parts[1])))
    return destinations


def load_bookings():
    bookings = []
    for line in read_lines(BOOKINGS_FILE):
        parts = line.split("|")
        bookings.append(Booking(int(parts[0]), parts[1], parts[2], parts[3],
                                int(parts[4]), parts[5], parts[6]))
    return bookings

# TRY: add print(parts) as the first line inside the loop in load_users and
#      run the app. What do you see before the first menu appears?
# TRY: with the app closed, add a destination of your own to
#      data/destinations.txt by hand, then run the app and look for it.
