# Lesson 15 - the column we missed: changing a table that is in use

We made a mistake, back in lesson 12, and it has been sitting in the list of
faults ever since: **a booking has a date and no time.** A driver knows which
day to turn up and not which hour.

Everybody forgets something. Requirements change after the software is in
use. So this lesson is not really about a time. It is about a question you
will face on every project you ever work on:

*How do you change the shape of a database that already has people's data
in it?*

## Run it

For this lesson to mean anything, you need a database that is already in
use. Bring your one from lesson 14, bookings and all. From inside this
folder:

```
mkdir data                                                Windows
copy ..\lesson14_sqlite_crud\data\uba.db data\uba.db

mkdir data                                                Mac and Linux
cp ../lesson14_sqlite_crud/data/uba.db data/uba.db
```

(If you never ran lesson 14, go back and run it, and book a ride or two.)

Look at what you have brought, then run the app, then look again:

```
python peek.py            Windows
python main.py
python peek.py

python3 peek.py           Mac and Linux
python3 main.py
python3 peek.py
```

The terminal says, once:

```
The database was upgraded: bookings now has a pickup_time column.
```

The second `peek` shows a new column on the end of `bookings`. Every old
booking is still there. Log in as `gerard`: old bookings say `(no time)`,
and the booking form has a **Time** box.

## What changed from lesson 14

| File | What happened |
|---|---|
| `database.py` | `upgrade_tables()` and `column_exists()` are new. Adding and reading a booking include the time. **The `CREATE TABLE` sentences are untouched.** |
| `models.py` | `Booking` has a `pickup_time`. |
| `places.py` | A list of times. |
| `validation.py` | `check_time`. |
| `pages/customer_page.py` | A Time dropdown on the booking form. |
| everything else | Not changed. |

## 1. The fix that does not work

The first idea everybody has is to edit the `CREATE TABLE`:

```sql
CREATE TABLE IF NOT EXISTS bookings (
    ...
    pickup_date  TEXT NOT NULL,
    pickup_time  TEXT NOT NULL,        -- added
    ...
```

Delete your database, run the app, and it works. You test it, it is fine,
you send it out.

Then it reaches somebody who has been using the app for a month. Their
`bookings` table exists. `IF NOT EXISTS` sees the table and **skips the
whole sentence**. Their table keeps its old shape. The code now expects a
column that is not there:

```
IndexError: No item with that key                                   (reading a booking)
sqlite3.OperationalError: table bookings has no column named pickup_time     (making one)
```

It worked on your computer because you deleted your data. They cannot
delete theirs. It is their business.

This is the most common way a working program breaks when it is updated.
The first TRY at the bottom of `database.py` walks you into it on purpose.

**`CREATE TABLE IF NOT EXISTS` describes how the table was born. It is not
a description of how the table looks today.** Once a table has been
created somewhere, that sentence will never run there again.

## 2. The fix that does: `ALTER TABLE`

```sql
ALTER TABLE bookings ADD COLUMN pickup_time TEXT NOT NULL DEFAULT ''
```

`ALTER TABLE` changes a table where it stands and keeps every row. This is
the fifth kind of SQL sentence in the course.

There is a catch. Run it a second time and it fails with `duplicate column
name: pickup_time`. `create_tables` was safe to run on every start because
of `IF NOT EXISTS`. sqlite3 has no `ADD COLUMN IF NOT EXISTS`. So we ask
first:

```python
def upgrade_tables(self) -> None:
    if not self.column_exists("bookings", "pickup_time"):
        self.run("ALTER TABLE bookings ADD COLUMN pickup_time TEXT NOT NULL DEFAULT ''")
```

`column_exists` asks the database for the list of columns of a table
(`PRAGMA table_info`, which `peek.py` has used since lesson 13) and looks
for the name.

Now the method is safe to call on every start. On a database that has the
column, it does nothing. That word from lesson 13 again: **idempotent**.

And look at what happens to a brand new database:

1. `create_tables()` makes `bookings` in its **old** shape.
2. `upgrade_tables()` finds no `pickup_time`, and adds it.

A new database and a month-old database go down **the same road**. There is
one way to arrive at today's shape, not two that must be kept in step. That
is why the `CREATE TABLE` was left alone.

This kind of change has a name: a **migration**.

## 3. What goes in the old rows?

The table may hold hundreds of bookings. Each of them now has a new column.
What is in it?

`NOT NULL` says there must be something, so sqlite3 will not let you add a
`NOT NULL` column without a `DEFAULT`. Do the third TRY to read its
complaint. Which default is a real decision:

| Default | Old bookings show | Good | Not so good |
|---|---|---|---|
| `''` (ours) | `(no time)` | honest. Nobody ever chose a time, and it says so. | every piece of code that reads a time must cope with `''` |
| `'09:00'` | `09:00` | nothing else needs to change | it is a lie. A driver will turn up at nine for a ride that was meant for six. |
| allow `NULL` | `None` | the database's own word for "unknown" | the same extra care as `''`, and `None` breaks `+` on text |

We chose honesty, and paid for it in `Booking.describe()`:

```python
when = self.pickup_time
if when == "":
    when = "(no time)"
```

That `if` is permanent. **Old data never goes away, and every later
version of the program has to be able to read it.** When you choose a
default, you are choosing what you will have to handle for ever.

## 4. The change ripples through every layer

Adding one field touched five files. Follow it down. This is the recipe
from `uba-basic` ("add a new attribute to a class"), grown up:

| Layer | File | What was added |
|---|---|---|
| Storage | `database.py` | the column, in `upgrade_tables`. The `INSERT`. The reading of the row. |
| Model | `models.py` | a parameter, an attribute, and its place in `describe()` |
| Information | `places.py` | the list of times that can be chosen |
| Checks | `validation.py` | `check_time` |
| Screen | `pages/customer_page.py` | a dropdown, a read, a check, and passing it on |

And three files that show bookings did **not** change: the driver's pages,
the admin's pages and `MyBookingsPage`. They call `booking.describe()`, and
`describe` learned about the time. Because every list asked the booking to
describe itself, the time appeared on five screens from one edit.

Look also at how the new parameter was added to `Booking`:

```python
def __init__(self, booking_id, customer, pickup, destination, pickup_date, fare,
             status="pending", driver="", pickup_time=""):
```

Last, and with a default. Every existing line that made a `Booking` still
works. A required parameter in the middle would have broken all of them at
once. The same thinking as the database default, one layer up.

## 5. Other ways to think about it

| Approach | How | When it fits |
|---|---|---|
| Look, then alter (ours) | `column_exists`, then `ALTER TABLE` | a few changes. Easy to read. |
| Try, and catch the refusal | `try: ALTER ... except sqlite3.OperationalError: pass` | shorter, and it also swallows every *other* error, such as a typing mistake in the SQL |
| Number the versions | keep a number in the database, and run "upgrade 1 to 2", "2 to 3" in order | what real projects do, once there are many changes |
| Delete the file and start again | | only while **you** are the only user. Never after. |

sqlite3 has a place to keep a version number. `PRAGMA user_version` reads
it and `PRAGMA user_version = 2` sets it. Exercise 4 asks you to use it.
Larger projects use a tool that does the same thing, such as Alembic for
Python. They all rest on what you have just done by hand.

## 6. What `ALTER TABLE` can and cannot do in sqlite3

| You want to | Can you? |
|---|---|
| add a column | yes: `ADD COLUMN` |
| rename a column | yes: `RENAME COLUMN old TO new` |
| rename a table | yes: `RENAME TO new_name` |
| remove a column | yes, in recent versions: `DROP COLUMN` |
| change a column's type, or add a `CHECK` to it | **no** |
| add a `PRIMARY KEY` or `UNIQUE` column | **no** |

For the last two, the recipe is: make a new table with the right shape,
copy every row across, drop the old table, rename the new one. That is a
serious operation.

So a column is cheap to add and expensive to change. **Think hardest about
the columns you start with**, and when you are unsure whether you will need
one, remember that adding it later is the easy case.

## 7. Before you change a database that matters

1. **Copy the file first.** `uba.db` is the whole database. A copy is a
   complete backup.
2. **Try the change on the copy.**
3. **Make the change safe to run twice.**
4. **Decide what the old rows will hold**, and make the code cope with it.

You did all four in this lesson.

## Exercises

1. Do the three TRYs at the bottom of `database.py`.
2. We missed something else. A driver cannot tell how many people are
   coming. Add a `passengers` column to `bookings`, with a sensible
   default, and take it through all five layers. What `CHECK` would you
   have liked to put on it, and why can you not add one now?
3. A customer books for today at an hour that has already gone. Refuse it.
   You will need `datetime.now()`. Which file does the check belong in?
4. Replace `column_exists` with a version number. Read `PRAGMA
   user_version`. If it is 0, do the upgrade and set it to 1. Add
   exercise 2 as the step from 1 to 2.
5. Old bookings say `(no time)`. Give the admin a page to set the time on
   one of them. Which letter of CRUD is that, and which SQL sentence?

## What is wrong with this version

Now that a booking has a time, some new questions can be asked, and the app
has no answer to any of them:

- A driver accepts a ride at 09:00 on the 25th. Then another, also at 09:00
  on the 25th. Nothing stops them.
- A customer clicks **Book this ride** twice. Two taxis arrive.
- And the oldest fault of all, from lesson 12: two drivers click **Accept**
  on the same ride at the same moment.

Next: [lesson16_safe_bookings](../lesson16_safe_bookings/).
