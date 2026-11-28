# database.py - keeps the users and the bookings in a sqlite3 database
#
# This class replaces FileStore. It has the SAME method names, takes the
# same things and gives the same things back, so the pages cannot tell
# the difference:
#
#                    FileStore (lesson 12)          Database (now)
#     Create         add a line to the file         INSERT INTO ... VALUES
#     Read           read every line, then search   SELECT ... FROM ... WHERE
#     Update         rewrite the whole file         UPDATE ... SET ... WHERE
#     Delete         rewrite the whole file         DELETE FROM ... WHERE
#
# NOTICE: this is the ONLY file in the app with SQL in it. The pages never
# see a table or a row. They call the methods below and get ordinary
# User and Booking objects back.

import os
import sqlite3

from models import Booking, User, make_user
from paths import DATA_FOLDER, data_path


class Database:

    def __init__(self, filename: str = "uba.db"):
        self.db_file = data_path(filename)

        if not os.path.exists(DATA_FOLDER):
            os.mkdir(DATA_FOLDER)

        self.create_tables()
        self.add_first_rows()

    # ==================== CONNECTING ====================

    def connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_file)

        # see lesson 13: the REFERENCES rules are only checked if asked
        connection.execute("PRAGMA foreign_keys = ON")

        # NOTICE: without this line a row comes back as a plain tuple, and
        # we would write row[3] and have to remember that 3 is the role.
        # With it, a row can be read by column NAME: row["role"].
        connection.row_factory = sqlite3.Row
        return connection

    # ---------- the two helpers that every other method uses ----------

    # NOTICE: every method below is one call to run() or to fetch().
    # Connecting, committing and closing are written here ONCE.

    def run(self, sql: str, values: tuple = ()) -> sqlite3.Cursor:
        # for SQL that CHANGES the database: INSERT, UPDATE, DELETE.
        # Gives back the cursor, which knows two useful things afterward:
        #     cursor.rowcount     how many rows were changed
        #     cursor.lastrowid    the number given to a newly added row
        connection = self.connect()
        # NOTICE: try ... finally. The "finally" lines run whether the
        # "try" lines worked or failed. So the connection is always
        # closed, even when the database refuses the change and raises an
        # error. The error itself still travels on to whoever called us.
        try:
            cursor = connection.execute(sql, values)
            connection.commit()             # really save
            return cursor
        finally:
            connection.close()

    def fetch(self, sql: str, values: tuple = ()) -> list:
        # for SQL that READS the database: SELECT.
        # Gives back a list of rows. An empty list means nothing matched.
        connection = self.connect()
        try:
            return connection.execute(sql, values).fetchall()
        finally:
            connection.close()

    # NOTICE: the question marks, in every method below. We NEVER build
    # SQL by joining the user's text into the sentence with +. We write ?
    # where a value goes, and hand the values over separately in a tuple.
    # The database then treats them purely as data. See the README for
    # what happens otherwise. It is called SQL injection.

    # ==================== SETTING UP ====================

    def create_tables(self) -> None:
        # the same two tables as lesson 13, word for word
        self.run("""
            CREATE TABLE IF NOT EXISTS users (
                username  TEXT PRIMARY KEY,
                password  TEXT NOT NULL,
                name      TEXT NOT NULL,
                role      TEXT NOT NULL CHECK (role IN ('customer', 'driver', 'admin')),
                phone     TEXT NOT NULL DEFAULT '',
                plate     TEXT NOT NULL DEFAULT ''
            )
        """)
        self.run("""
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

    def add_first_rows(self) -> None:
        # a brand new database is empty, and an app nobody can log in to
        # is no use. So the first time, and only the first time, we put
        # in the accounts that the text files used to come with.
        if len(self.fetch("SELECT username FROM users")) > 0:
            return                          # not new: leave it alone

        self.add_user(make_user("admin", "admin", "admin123", "Site Admin", ""))
        self.add_user(make_user("driver", "kwame", "drive123", "Kwame Joseph", "HDK 2210"))
        self.add_user(make_user("driver", "shiva", "drive123", "Shiva Maharaj", "HCZ 7734"))
        self.add_user(make_user("customer", "gerard", "pax123", "Gerard Ragbir", "868-555-0142"))

        self.add_booking(Booking(0, "gerard", "Chaguanas", "Piarco Airport", "2026-12-05", 100))

    # ==================== USERS ====================

    def user_from_row(self, row: sqlite3.Row) -> User:
        # turns one row of the users table into a Customer, Driver or
        # Admin. This is the database's version of line.split("|").
        if row["role"] == "driver":
            extra = row["plate"]
        else:
            extra = row["phone"]
        return make_user(row["role"], row["username"], row["password"], row["name"], extra)

    # ---------- READ ----------

    def read_users(self) -> list:
        # SELECT * means "every column". ORDER BY sorts the rows.
        users = []
        for row in self.fetch("SELECT * FROM users ORDER BY username"):
            users.append(self.user_from_row(row))
        return users

    def find_user(self, username: str) -> User | None:
        # NOTICE: WHERE. The DATABASE finds the row. FileStore read every
        # line of the file and searched them in Python. With a million
        # users this still answers at once, because a primary key is
        # looked up, not searched for.
        # NOTICE: (username,) with a comma. A tuple of ONE thing needs the
        # comma. Without it, (username) is only username in brackets.
        rows = self.fetch("SELECT * FROM users WHERE username = ?", (username,))
        if len(rows) == 0:
            return None
        return self.user_from_row(rows[0])

    # ---------- CREATE ----------

    def add_user(self, user: User) -> bool:
        # each kind of user fills in the column that belongs to it
        phone = ""
        plate = ""
        if user.role == "customer":
            phone = user.phone
        if user.role == "driver":
            plate = user.plate

        # NOTICE: FileStore first LOOKED to see whether the username was
        # taken, and then added the line. We do not look. We try, and the
        # PRIMARY KEY rule refuses a second row with the same username.
        # That refusal arrives as an IntegrityError, and we turn it into
        # the same False that FileStore returned.
        try:
            self.run("INSERT INTO users (username, password, name, role, phone, plate) "
                     "VALUES (?, ?, ?, ?, ?, ?)",
                     (user.username, user.password, user.name, user.role, phone, plate))
        except sqlite3.IntegrityError:
            return False
        return True

    # ---------- UPDATE ----------

    def update_user(self, changed: User) -> bool:
        # NOTICE: one row is changed, where it lies. FileStore read every
        # user and wrote every user back.
        # NOTICE: the WHERE. An UPDATE with no WHERE changes EVERY row in
        # the table. Always write the WHERE first.
        cursor = self.run("UPDATE users SET password = ?, name = ? WHERE username = ?",
                          (changed.password, changed.name, changed.username))
        return cursor.rowcount == 1         # was exactly one row changed?

    # ---------- DELETE ----------

    def delete_user(self, username: str) -> bool:
        # NOTICE: something FileStore could not do. If this user is the
        # customer or the driver of any booking, the REFERENCES rule
        # refuses the delete, and we return False. No booking can be left
        # pointing at a user who is gone.
        try:
            cursor = self.run("DELETE FROM users WHERE username = ?", (username,))
        except sqlite3.IntegrityError:
            return False
        return cursor.rowcount == 1

    # ==================== BOOKINGS ====================

    def booking_from_row(self, row: sqlite3.Row) -> Booking:
        # NOTICE: no int() here. The fare went in as a number and comes
        # out as a number, because the column is INTEGER. FileStore had
        # to convert every number by hand.
        # NOTICE: a booking with no driver has NULL in that column, which
        # arrives as None. The rest of the app uses "" for "no driver",
        # so we translate, here at the border and nowhere else.
        driver = row["driver"]
        if driver is None:
            driver = ""
        return Booking(row["booking_id"], row["customer"], row["pickup"], row["destination"],
                       row["pickup_date"], row["fare"], row["status"], driver)

    # ---------- READ ----------

    def read_bookings(self) -> list:
        bookings = []
        for row in self.fetch("SELECT * FROM bookings ORDER BY booking_id"):
            bookings.append(self.booking_from_row(row))
        return bookings

    def find_booking(self, booking_id: int) -> Booking | None:
        rows = self.fetch("SELECT * FROM bookings WHERE booking_id = ?", (booking_id,))
        if len(rows) == 0:
            return None
        return self.booking_from_row(rows[0])

    # ---------- CREATE ----------

    def add_booking(self, booking: Booking) -> int:
        # NOTICE: booking_id is not in the list of columns. We do not
        # choose it. AUTOINCREMENT does, and cursor.lastrowid tells us
        # what it chose. FileStore read every line to find the highest.
        cursor = self.run("INSERT INTO bookings (customer, pickup, destination, pickup_date, fare) "
                          "VALUES (?, ?, ?, ?, ?)",
                          (booking.customer, booking.pickup, booking.destination,
                           booking.pickup_date, booking.fare))
        booking.booking_id = cursor.lastrowid
        return booking.booking_id

    # ---------- UPDATE ----------

    def update_booking(self, changed: Booking) -> bool:
        # the other half of the translation: "" goes in as NULL
        driver = changed.driver
        if driver == "":
            driver = None
        cursor = self.run("UPDATE bookings SET status = ?, driver = ? WHERE booking_id = ?",
                          (changed.status, driver, changed.booking_id))
        return cursor.rowcount == 1

# TRY: take the WHERE off the UPDATE in update_user (and its last value),
#      change your name in the app, then run peek.py. Everybody has your
#      name. Put the WHERE back, delete data/uba.db and start again.
# TRY: take the comma out of (username,) in find_user and log in. Read the
#      last line of the error.
# TRY: take connection.commit() out of run(). Register a user, close the
#      app, and run peek.py. Where is the user? Put the line back.
