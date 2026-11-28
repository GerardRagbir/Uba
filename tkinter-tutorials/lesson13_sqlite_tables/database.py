# database.py - keeps the users and the bookings in a sqlite3 database
#
# Run this file by itself to make the database:
#     python database.py            Windows
#     python3 database.py           Mac and Linux
#
# A database holds TABLES. A table is like one sheet of a spreadsheet:
# columns with names along the top, and one row for each thing. Where
# file_store.py had two text files, this has ONE file, data/uba.db, with
# two tables in it:
#
#     users       one row for each user        (was users.txt)
#     bookings    one row for each booking     (was bookings.txt)
#
# We talk to a database in a language called SQL. It is written inside
# Python as text, in quotes. This lesson uses one kind of SQL sentence:
#     CREATE TABLE ...        make a table
#
# sqlite3 comes with Python. There is nothing to install.

import os
import sqlite3

from paths import DATA_FOLDER, data_path


class Database:

    # NOTICE: a parameter with a default. Database() uses the real file.
    # Database("test.db") uses another, which is handy for experiments
    # that should not touch the real data.
    def __init__(self, filename: str = "uba.db"):
        self.db_file = data_path(filename)

        if not os.path.exists(DATA_FOLDER):
            os.mkdir(DATA_FOLDER)

        # NOTICE: called EVERY time the app starts, not only the first.
        # The SQL below is written so that this is safe. See IF NOT EXISTS.
        self.create_tables()

    def connect(self) -> sqlite3.Connection:
        # a connection is an open line to the database file. If the file
        # is not there yet, connecting makes it, empty.
        connection = sqlite3.connect(self.db_file)

        # NOTICE: sqlite3 only checks the REFERENCES rules (further down)
        # when it is asked to, on every new connection. Forget this line
        # and those rules are quietly ignored. So connecting is done in
        # ONE method, and nothing else in the class calls sqlite3.connect.
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def create_tables(self) -> None:
        connection = self.connect()

        # NOTICE: three quotes let a piece of text run over several lines,
        # so that the SQL can be laid out to be read.
        #
        # Each line inside the brackets is one column:
        #     its name      its type      the rules for what may go in it
        #
        # The types:   TEXT is a str.   INTEGER is an int.
        #
        # The rules:
        #   IF NOT EXISTS  make the table only if there is none by that
        #                  name. Without it, the second start of the app
        #                  would stop with "table users already exists".
        #   PRIMARY KEY    the column that identifies a row. No two rows
        #                  may have the same value in it.
        #   NOT NULL       this column may never be left empty.
        #   DEFAULT ''     if no value is given, use this one.
        #   CHECK (...)    the value must pass this test.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username  TEXT PRIMARY KEY,
                password  TEXT NOT NULL,
                name      TEXT NOT NULL,
                role      TEXT NOT NULL CHECK (role IN ('customer', 'driver', 'admin')),
                phone     TEXT NOT NULL DEFAULT '',
                plate     TEXT NOT NULL DEFAULT ''
            )
        """)

        # NOTICE: one table holds all three kinds of user. A row uses the
        # phone column if it is a customer and the plate column if it is a
        # driver, and leaves the other one empty. The role column says
        # which kind of object to make when the row is read.

        # More rules:
        #   INTEGER PRIMARY KEY AUTOINCREMENT
        #                  the database gives each new row the next
        #                  number, and never uses a number twice.
        #   REFERENCES users (username)
        #                  the value must be the username of a row that
        #                  really exists in the users table. A booking
        #                  cannot point at nobody.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                booking_id   INTEGER PRIMARY KEY AUTOINCREMENT,
                customer     TEXT NOT NULL REFERENCES users (username),
                pickup       TEXT NOT NULL,
                destination  TEXT NOT NULL,
                pickup_date  TEXT NOT NULL,
                fare         INTEGER NOT NULL CHECK (fare >= 0),
                status       TEXT NOT NULL DEFAULT 'pending'
                             CHECK (status IN ('pending', 'accepted', 'completed', 'cancelled')),
                driver       TEXT REFERENCES users (username)
            )
        """)

        # NOTICE: the driver column has no NOT NULL. It is ALLOWED to be
        # empty, because a booking has no driver until one accepts. The
        # database's word for "no value here" is NULL, and Python's word
        # for the same thing is None.

        # NOTICE: commit means "really save what I just did". close hangs
        # up the line. Changes that are not committed are thrown away.
        connection.commit()
        connection.close()


# NOTICE: the "if" from lesson 5. These lines run when you RUN this file,
# and are skipped when another file imports it.
if __name__ == "__main__":
    database = Database()
    print("The database is ready: " + database.db_file)
    print("Now run peek.py to look inside it.")

# TRY: run this file twice. The second run changes nothing and gives no
#      error. Which three words in the SQL make that true?
# TRY: take those three words out of the users table, and run it twice.
#      Read the last line of the error. Put them back.
# TRY: change INTEGER to INTEGRE in the bookings table, delete data/uba.db
#      and run it. No error. sqlite3 is relaxed about the names of types.
#      It does not check your spelling here, so you must. Change it back
#      and delete data/uba.db again.
