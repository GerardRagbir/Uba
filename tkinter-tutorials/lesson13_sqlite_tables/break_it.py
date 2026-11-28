# break_it.py - tries to put bad data in the database, and shows it refuse
#
#     python break_it.py            Windows
#     python3 break_it.py           Mac and Linux
#
# Run database.py first. This is an experiment, not part of the app.
#
# NOTICE: this file never calls commit. Everything it does is thrown away
# when the connection closes, so your database is left as it was.

import sqlite3

from database import Database

database = Database()
connection = database.connect()


def attempt(what: str, sql: str) -> None:
    # tries one SQL sentence and prints what the database said about it
    print()
    print(what)
    print("    " + sql)
    try:
        connection.execute(sql)
        print("    ACCEPTED")
    # NOTICE: IntegrityError is how sqlite3 says "that would break one of
    # the rules of the table". "as error" gives us the error itself, and
    # str(error) is its message.
    except sqlite3.IntegrityError as error:
        print("    REFUSED: " + str(error))


# INSERT INTO adds a row. It is the subject of lesson 14. Here we only
# want to watch the rules at work.

attempt("1. A good user.",
        "INSERT INTO users (username, password, name, role) VALUES ('ria', 'secret1', 'Ria Ali', 'driver')")

attempt("2. The same username again.                    (PRIMARY KEY)",
        "INSERT INTO users (username, password, name, role) VALUES ('ria', 'other99', 'Ria Two', 'customer')")

attempt("3. A user with no name.                        (NOT NULL)",
        "INSERT INTO users (username, password, role) VALUES ('sam', 'secret1', 'customer')")

attempt("4. A role we do not have.                      (CHECK)",
        "INSERT INTO users (username, password, name, role) VALUES ('zed', 'secret1', 'Zed', 'pilot')")

attempt("5. A booking for somebody who does not exist.  (REFERENCES)",
        "INSERT INTO bookings (customer, pickup, destination, pickup_date, fare) "
        "VALUES ('nobody', 'Arima', 'Chaguanas', '2026-12-25', 80)")

attempt("6. A booking with a fare below zero.           (CHECK)",
        "INSERT INTO bookings (customer, pickup, destination, pickup_date, fare) "
        "VALUES ('ria', 'Arima', 'Chaguanas', '2026-12-25', -5)")

attempt("7. A good booking. Status and driver are left out.",
        "INSERT INTO bookings (customer, pickup, destination, pickup_date, fare) "
        "VALUES ('ria', 'Arima', 'Chaguanas', '2026-12-25', 80)")

print()
print("The good booking, read back. Look at what the database filled in:")
for row in connection.execute("SELECT * FROM bookings WHERE customer = 'ria'").fetchall():
    print("    " + str(row))

# no commit, so none of this is kept
connection.close()

# TRY: in database.py, put a # in front of the line with PRAGMA
#      foreign_keys, and run this file again. What happened to number 5?
#      Take the # out again.
# TRY: add an attempt of your own: a booking with the status 'lost'.
