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
# Lesson 16: update_booking is GONE. Nobody may set the status of a
# booking to whatever they like any more. In its place are five methods,
# one for each move a booking is allowed to make, at the bottom of this
# file. Each of them checks and changes in ONE SQL sentence.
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

        # NOTICE: the order. Make the tables if they are missing, THEN
        # bring them up to date, THEN put in the first rows.
        self.create_tables()
        self.upgrade_tables()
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
        # NOTICE: these two sentences have NOT been edited. The new column
        # is not added here. Read upgrade_tables, below, for why.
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

    # ---------- changing a table that already exists ----------

    def column_exists(self, table: str, column: str) -> bool:
        # asks the database for the columns of a table, and looks for one.
        # NOTICE: the table name is joined on with +, which the last
        # lesson told you never to do. A ? can only stand for a VALUE,
        # never for the name of a table or a column. It is safe here for
        # one reason: the name comes from our own code, a few lines down,
        # and never from anything a user typed.
        for row in self.fetch("PRAGMA table_info(" + table + ")"):
            if row["name"] == column:
                return True
        return False

    def upgrade_tables(self) -> None:
        # We forgot something. A booking has a date and no time.
        #
        # The obvious fix is to add a pickup_time line to the CREATE TABLE
        # above. That works on a NEW database, and does nothing at all to
        # one that exists, because IF NOT EXISTS skips the whole sentence
        # when the table is already there. Everybody who has been using
        # the app would then crash with "table bookings has no column
        # named pickup_time" the first time they booked a ride.
        #
        # So the table is changed where it stands, with ALTER TABLE.
        #
        # NOTICE: look before you leap. ALTER TABLE ... ADD COLUMN fails
        # with "duplicate column name" if the column is already there,
        # and sqlite3 has no "ADD COLUMN IF NOT EXISTS". So we ask first.
        # That makes this method safe to run on every start, the same as
        # create_tables.
        if not self.column_exists("bookings", "pickup_time"):
            # NOTICE: NOT NULL DEFAULT ''. The table may already hold
            # rows, and each of them needs SOMETHING in the new column.
            # A NOT NULL column cannot be added without a default. We use
            # empty text, which honestly means "no time was ever given".
            self.run("ALTER TABLE bookings ADD COLUMN pickup_time TEXT NOT NULL DEFAULT ''")
            print("The database was upgraded: bookings now has a pickup_time column.")

        # ----- lesson 16: two rules about TIME, kept by the database -----
        #
        # A UNIQUE INDEX says "no two rows may have the same values in
        # these columns". The WHERE on the end narrows it to "no two rows
        # OF THIS KIND". Read the first one aloud:
        #
        #     no two ACCEPTED bookings may have the same driver, date and
        #     time
        #
        # That is the sentence "a driver cannot be in two places at
        # once", written so that the database itself will refuse to break
        # it. A cancelled or completed booking is outside the WHERE, so it
        # does not count, and the driver is free again.
        #
        # pickup_time != '' leaves out the old bookings from before lesson
        # 15, which have no time and so cannot clash with anything.
        self.add_rule(
            "one_ride_per_driver_at_a_time",
            "CREATE UNIQUE INDEX IF NOT EXISTS one_ride_per_driver_at_a_time "
            "ON bookings (driver, pickup_date, pickup_time) "
            "WHERE status = 'accepted' AND pickup_time != ''")

        #     no two LIVE bookings (pending or accepted) may have the same
        #     customer, date and time
        self.add_rule(
            "one_ride_per_customer_at_a_time",
            "CREATE UNIQUE INDEX IF NOT EXISTS one_ride_per_customer_at_a_time "
            "ON bookings (customer, pickup_date, pickup_time) "
            "WHERE status IN ('pending', 'accepted') AND pickup_time != ''")

    def add_rule(self, name: str, sql: str) -> None:
        # NOTICE: a rule cannot be switched on if the rows already in the
        # table break it. A database that was in use before today may
        # hold a driver who really is booked twice at 09:00. The database
        # refuses to make the index, and we must not let that stop the
        # app from starting. We say so, carry on without the rule, and it
        # is switched on at the first start after the clash is cleared.
        try:
            self.run(sql)
        except sqlite3.IntegrityError:
            print("The rule " + name + " could not be switched on, because bookings")
            print("already in the database break it. Cancel one of each clashing")
            print("pair as admin, and start the app again.")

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

        self.add_booking(Booking(0, "gerard", "Chaguanas", "Piarco Airport", "2026-12-05", 100,
                                 pickup_time="09:00"))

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
                       row["pickup_date"], row["fare"], row["status"], driver,
                       row["pickup_time"])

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
        # gives back the number of the new booking, or 0 if the customer
        # already has a ride at that date and time.
        # NOTICE: we do not look first. We try, and the customer's unique
        # index refuses a second live booking for the same moment. Two
        # quick clicks on the button now make ONE booking.
        try:
                cursor = self.run("INSERT INTO bookings "
                              "(customer, pickup, destination, pickup_date, pickup_time, fare) "
                              "VALUES (?, ?, ?, ?, ?, ?)",
                              (booking.customer, booking.pickup, booking.destination,
                               booking.pickup_date, booking.pickup_time, booking.fare))
        except sqlite3.IntegrityError:
            return 0
        booking.booking_id = cursor.lastrowid
        return booking.booking_id

    # ==================== CHANGING A BOOKING ====================
    #
    # The life of a booking, and the method for each arrow:
    #
    #     pending  --accept_booking-->   accepted  --complete_booking-->  completed
    #        ^                              |
    #        +------release_booking---------+
    #
    #     pending or accepted  --cancel_booking / cancel_any_booking-->  cancelled
    #
    # Every method below has the same shape, and returns the same way as
    # the checks in validation.py:
    #     ""          it was done
    #     a message   it was not, and this is why
    #
    # NOTICE: the WHERE in each one. It names the booking AND the state
    # it must be in AND whose it must be. If any of that is no longer
    # true, the sentence matches no row, changes nothing, and rowcount is
    # 0. The checking and the changing are ONE sentence, done by the
    # database as a single act. There is no moment in between for anybody
    # else to slip into.

    def accept_booking(self, booking_id: int, driver: str) -> str:
        try:
            cursor = self.run(
                "UPDATE bookings SET status = 'accepted', driver = ? "
                "WHERE booking_id = ? AND status = 'pending'",
                (driver, booking_id))
        except sqlite3.IntegrityError:
            # the driver's unique index refused: they are already
            # driving somebody at that date and time
            return "You already have a ride at that date and time."

        # NOTICE: rowcount is the answer to "did I get it?". Two drivers
        # can send this sentence in the same instant. The database takes
        # them one at a time. The first finds the booking pending and
        # changes it: rowcount 1. The second finds it accepted, matches
        # nothing, and changes nothing: rowcount 0.
        if cursor.rowcount == 0:
            return "That ride is no longer waiting. Another driver may have taken it."
        return ""

    def complete_booking(self, booking_id: int, driver: str) -> str:
        # only the driver who accepted it, and only while it is accepted
        cursor = self.run(
            "UPDATE bookings SET status = 'completed' "
            "WHERE booking_id = ? AND driver = ? AND status = 'accepted'",
            (booking_id, driver))
        if cursor.rowcount == 0:
            return "Only a trip you have accepted can be completed."
        return ""

    def release_booking(self, booking_id: int, driver: str) -> str:
        # the driver gives a ride back, and it waits for another driver.
        # NOTICE: two columns change together. NULL is the SQL word for
        # "no driver", and it is written into the sentence itself.
        cursor = self.run(
            "UPDATE bookings SET status = 'pending', driver = NULL "
            "WHERE booking_id = ? AND driver = ? AND status = 'accepted'",
            (booking_id, driver))
        if cursor.rowcount == 0:
            return "Only a trip you have accepted can be given back."
        return ""

    def cancel_booking(self, booking_id: int, customer: str) -> str:
        # NOTICE: "AND customer = ?". Nobody can cancel somebody else's
        # ride, even by sending a booking number that is not theirs. The
        # page does not have to remember to check. The sentence cannot do
        # it.
        # NOTICE: a customer may now cancel an ACCEPTED ride as well as a
        # pending one. Cancelling it takes it out of the driver's unique
        # index, so the driver is free at that time again, by itself.
        # The driver's name stays on the row, as a record of who had it.
        cursor = self.run(
            "UPDATE bookings SET status = 'cancelled' "
            "WHERE booking_id = ? AND customer = ? AND status IN ('pending', 'accepted')",
            (booking_id, customer))
        if cursor.rowcount == 0:
            return "Only a pending or accepted booking of your own can be cancelled."
        return ""

    def cancel_any_booking(self, booking_id: int) -> str:
        # for the admin: anybody's booking, as long as it is still live
        cursor = self.run(
            "UPDATE bookings SET status = 'cancelled' "
            "WHERE booking_id = ? AND status IN ('pending', 'accepted')",
            (booking_id,))
        if cursor.rowcount == 0:
            return "A completed or cancelled booking cannot be cancelled."
        return ""

# TRY: in accept_booking, take "AND status = 'pending'" out of the WHERE,
#      then run two_drivers.py. Who ends up with the ride in THE NEW WAY,
#      and what was each driver told? Put it back.
# TRY: in cancel_booking, take out "AND customer = ?" (and its value).
#      Nothing in the app looks different. What can now go wrong, and who
#      would have to make a mistake for it to happen?
