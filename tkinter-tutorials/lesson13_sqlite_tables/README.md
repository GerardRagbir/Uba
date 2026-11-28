# Lesson 13 - sqlite3: making the tables, safely

Lesson 12 ended with a list of things a text file cannot do. A database
answers most of them. Python comes with one, **sqlite3**, and there is
nothing to install.

We move in two steps, so that each can be seen clearly:

- **This lesson:** build the database and its tables, beside the app. The
  app does not use it yet.
- **Lesson 14:** move the app on to it, and delete `file_store.py`.

So this lesson is about one question. *Before a single row goes in, how do
we make a table that cannot be filled with rubbish?*

## Run it

The app is lesson 12's, unchanged. The new things are three files you run
by hand, in this order:

```
python database.py            Windows
python peek.py
python break_it.py

python3 database.py           Mac and Linux
python3 peek.py
python3 break_it.py
```

1. `database.py` makes `data/uba.db` with two empty tables.
2. `peek.py` prints the tables and their columns.
3. `break_it.py` tries seven things, five of them wrong, and prints what the
   database said to each.

Read the output of the third one slowly. The database refused bad data **by
itself**. No `if` of ours was involved.

## What changed from lesson 12

| File | What happened |
|---|---|
| `database.py` | **New.** The `Database` class. So far it can only make its tables. |
| `peek.py` | **New.** Prints what is in the database. Not part of the app. |
| `break_it.py` | **New.** An experiment. Not part of the app. |
| everything else | Not changed. The app still runs on the text files. |

## 1. What a database is

| Text files (lesson 12) | sqlite3 |
|---|---|
| two files, `users.txt` and `bookings.txt` | **one** file, `data/uba.db` |
| a file | a **table** |
| a line | a **row** |
| a piece between two `\|` | a **column**, with a name and a type |
| "piece 5 is the fare", known only to our code | the column is called `fare`, and the database knows it |
| you can read it in an editor | you cannot. Use `peek.py`. |
| any text can be written on any line | the table has **rules**, and refuses what breaks them |

We talk to it in **SQL**, a language of its own, written inside Python as
text. You need about six kinds of SQL sentence for this whole course. This
lesson uses one.

`data/uba.db` is not in the repository. This repo's `.gitignore` leaves
`*.db` files out, because a database is made by running the program. That
is why you had to run `database.py` first.

## 2. Three steps to talk to it

```python
connection = sqlite3.connect(self.db_file)     # 1. open a line to the file
connection.execute("CREATE TABLE ...")         # 2. send SQL down it
connection.commit()                            # 3. really save
connection.close()                             #    and hang up
```

| Call | What it does | If you forget it |
|---|---|---|
| `connect(path)` | opens the file, and makes it if it is not there | |
| `execute(sql)` | runs one SQL sentence | |
| `commit()` | makes your changes permanent | the changes vanish when you close. No error. |
| `close()` | lets go of the file | the file may stay locked |

A forgotten `commit()` is the first classic mistake. The program runs,
nothing complains, and the data is not there. `break_it.py` uses this on
purpose: it never commits, so it leaves no mess behind.

## 3. Reading a `CREATE TABLE`

```sql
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
```

Each line is one column: **a name, a type, and its rules.**

Put it next to the class from lesson 12. It is the same list:

| `Booking.__init__` | Column | SQL type | Python type |
|---|---|---|---|
| `self.booking_id` | `booking_id` | `INTEGER` | `int` |
| `self.customer` | `customer` | `TEXT` | `str` |
| `self.pickup` | `pickup` | `TEXT` | `str` |
| `self.destination` | `destination` | `TEXT` | `str` |
| `self.pickup_date` | `pickup_date` | `TEXT` | `str` |
| `self.fare` | `fare` | `INTEGER` | `int` |
| `self.status` | `status` | `TEXT` | `str` |
| `self.driver` | `driver` | `TEXT` | `str` |

**A class becomes a table. An attribute becomes a column. An object becomes
a row.** That sentence is most of what there is to designing a database for
a program you have already written.

The types you will use:

| SQL type | Holds | Python |
|---|---|---|
| `TEXT` | text | `str` |
| `INTEGER` | whole numbers | `int` |
| `REAL` | numbers with a decimal point | `float` |
| `NULL` | "no value here" | `None` |

sqlite3 has no date type. A date is kept as `TEXT`, in `year-month-day`,
which is why lesson 12 insisted on that shape.

## 4. The rules, and why each one is there

This is the "safely" in the title. Each rule below is one thing our code
no longer has to remember to check.

| Rule | Meaning | What it stops | In `break_it.py` |
|---|---|---|---|
| `IF NOT EXISTS` | make the table only if it is not there | a crash on the second start of the app | |
| `PRIMARY KEY` | this column identifies the row. No duplicates. | two users called `ria` | attempt 2 |
| `NOT NULL` | this column must have a value | a user with no name | attempt 3 |
| `DEFAULT 'pending'` | the value to use when none is given | a new booking with no status | attempt 7 |
| `CHECK (...)` | the value must pass this test | a role of `pilot`, a fare of `-5` | attempts 4 and 6 |
| `REFERENCES users (username)` | the value must exist in that column of that table | a booking for nobody | attempt 5 |
| `AUTOINCREMENT` | the database picks the next number, and never reuses one | two bookings numbered 3 | |

### `IF NOT EXISTS`: safe to run again and again

`create_tables()` is called every time the app starts. The first time, the
tables are made. Every time after, the three words turn the sentence into
"do nothing". An operation that can be repeated without harm is called
**idempotent**. Setting-up code should always be like this, because you
cannot know whether it has been run before.

**It makes the table only if it is missing. It does not check that an
existing table matches what you wrote.** If you edit the SQL later and add a
column, an existing database keeps its old shape and says nothing. That
trap is the whole of lesson 15.

### `PRIMARY KEY`: how a row is identified

Every table needs a column that is different for every row.

| Table | Primary key | Why that one |
|---|---|---|
| `users` | `username` | people choose it, and it must be unique anyway |
| `bookings` | `booking_id` | nothing about a booking is naturally unique, so we number them |

In lesson 12 the store worked out the next booking number itself, by
reading every line to find the highest. `AUTOINCREMENT` hands that job to
the database.

### `REFERENCES`: a booking cannot point at nobody

In lesson 12 a booking held a username, and we called it a **key**. The
last list of faults included this one: delete `gerard`, and his bookings
are left pointing at a user who does not exist.

`customer TEXT NOT NULL REFERENCES users (username)` makes that impossible.
The database will not accept a booking whose customer is not in `users`,
and will not delete a user who still has bookings. A column that points at
another table's primary key is a **foreign key**.

```mermaid
erDiagram
    users ||--o{ bookings : "customer"
    users ||--o{ bookings : "driver"
    users {
        TEXT username PK
        TEXT password
        TEXT name
        TEXT role
        TEXT phone
        TEXT plate
    }
    bookings {
        INTEGER booking_id PK
        TEXT customer FK
        TEXT pickup
        TEXT destination
        TEXT pickup_date
        INTEGER fare
        TEXT status
        TEXT driver FK
    }
```

Read the lines as "one user has many bookings". There are two of them,
because a booking points at `users` twice: once for its customer, once for
its driver.

One thing about sqlite3 in particular: **it only enforces `REFERENCES` if
you ask, on every connection**, with `PRAGMA foreign_keys = ON`. Leave that
out and the rule is silently ignored. So our class has exactly one method
that connects, and it always sends that line. Do the first TRY in
`break_it.py` to watch the rule disappear.

### `NULL`: no value at all

`driver` is the only column without `NOT NULL`. A booking has no driver
until one accepts, and that has to be sayable. `NULL` means "nothing has
been put here". It is not the same as empty text `''`. It comes back to
Python as `None`. Look at the last line that `break_it.py` prints.

### `CHECK`: the list of allowed words

`status` is text, and text can be anything, including `'acepted'`. The
`CHECK` lists the four words that are allowed. One spelling mistake
anywhere in our code is now a loud error on the spot, where before it was
a booking that silently vanished from every list.

## 5. Three classes, one table

`Customer`, `Driver` and `Admin` are three classes, and there is one
`users` table. The `role` column says which class a row belongs to, and the
`phone` and `plate` columns are used by one role each.

There were other ways to do it:

| Design | Looks like | Good | Not so good |
|---|---|---|---|
| One table for the family (ours) | `users`, with `role`, `phone`, `plate` | one place to look up a username. Logging in is one query. | some columns are empty for some rows |
| One table for each class | `customers`, `drivers`, `admins` | no empty columns | logging in must search three tables. A username could exist in two. |
| A shared table and an extra table for each | `users`, and `customer_details`, `driver_details` | no empty columns and one place for usernames | reading one user takes two tables |

For three small classes that differ by one field, the first is the simplest
thing that works. If drivers one day have ten fields of their own, the
third becomes worth its cost. There is rarely one right answer in database
design. There is a list of trade-offs, and you should be able to say which
you chose and why.

## 6. Two rules of safety, before lesson 14

- **Two layers of checking, not one.** The form still validates. The
  database also has rules. The form gives a kind message. The database is
  the last line of defence, for the day somebody writes a new form and
  forgets a check.
- **The `.db` file is the data.** Copy it and you have a backup. Delete it
  and everything is gone. Before any experiment on a database you care
  about, copy the file first.

## Looking inside without `peek.py`

- In VS Code, install an extension such as **SQLite Viewer** and click the
  `.db` file.
- **DB Browser for SQLite** (<https://sqlitebrowser.org>) is a free program
  that shows tables like a spreadsheet.
- From Python 3.12 there is a small command line: `python -m sqlite3 data\uba.db`
  on Windows, `python3 -m sqlite3 data/uba.db` on Mac and Linux. Type
  `SELECT * FROM users;` and press Enter, and `.quit` to leave.

## Exercises

1. Do the TRYs at the bottom of `database.py` and `break_it.py`.
2. Add a `CHECK` so that a username is at least 3 characters long. The SQL
   function is `length(username)`. Delete `data/uba.db`, run `database.py`,
   and add an attempt to `break_it.py` that proves it works.
3. Add a third table, `vehicles`, with a plate, a make, a number of seats
   and the username of its driver. Which column is the primary key? Which
   is a foreign key? What `CHECK` belongs on the seats?
4. Why did exercise 2 tell you to delete the database file first? What
   would have happened if you had not? (This is lesson 15.)
5. The official page for everything in this lesson is
   <https://docs.python.org/3/library/sqlite3.html>, and for the SQL,
   <https://www.sqlite.org/lang_createtable.html>. Find `PRIMARY KEY` on
   the second.

## What is wrong with this version

The database is empty and the app does not know it exists.

Next: [lesson14_sqlite_crud](../lesson14_sqlite_crud/).
