# Lesson 14 - sqlite3: adding, reading, updating and deleting

The tables exist. This lesson moves the app on to them. `file_store.py` is
deleted, and so are the two text files.

Lesson 10 made a promise: because no page ever touched the file, no page
would need rewriting. This is the lesson where that promise is kept, and
you should check it for yourself.

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

The same app, the same logins. The first run makes `data/uba.db` and puts
the usual four accounts in it. Use the app as all three roles, and after
each step run the peek program in a second terminal to see the rows:

```
python peek.py            Windows
python3 peek.py           Mac and Linux
```

Then try the things that used to go wrong:

- Register with a `|` in your name. It is accepted.
- Book a ride, then try to delete your account.

## What changed from lesson 13

| File | What happened |
|---|---|
| `database.py` | Finished. Every method `FileStore` had, with the same name. |
| `file_store.py` | **Deleted.** |
| `data/users.txt`, `data/bookings.txt` | **Deleted.** |
| `break_it.py` | Deleted. It was an experiment for lesson 13. |
| `app.py` | **Two lines**: the import, and `self.store = Database()`. |
| `models.py` | `to_line()` and `extra()` removed. |
| `validation.py` | The two rules about `\|` removed. |
| `pages/account_page.py`, `pages/admin_page.py` | One message each, about deleting a user who has bookings. |
| `peek.py` | Prints the rows as well as the columns. |
| `login_page.py`, `register_page.py`, `customer_page.py`, `driver_page.py`, `base_page.py` | Not changed. |

Do this before you read on. Open `pages/customer_page.py` in this folder
and in `lesson12_bookings`, and compare them. In VS Code, right-click one
file and choose **Select for Compare**, then right-click the other and
choose **Compare with Selected**. They are the same file. A whole booking
system changed its storage and the booking form did not notice.

## 1. Why the swap was two lines

Every page talks to `self.app.store`, and only ever calls its methods:

```python
user = self.app.store.find_user(username)
number = self.app.store.add_booking(booking)
```

A page never asked *how* the store finds a user. So any object with a
`find_user` method that takes a username and gives back a `User` or `None`
will do. `Database` was written to match `FileStore` method for method:

| Method | Takes | Returns | `FileStore` did | `Database` does |
|---|---|---|---|---|
| `find_user` | `str` | `User \| None` | read every line, search | `SELECT ... WHERE username = ?` |
| `read_users` | | `list` | read every line | `SELECT * FROM users` |
| `add_user` | `User` | `bool` | search, then append a line | `INSERT`, and let the primary key refuse a duplicate |
| `update_user` | `User` | `bool` | rewrite the whole file | `UPDATE ... WHERE username = ?` |
| `delete_user` | `str` | `bool` | rewrite the whole file | `DELETE ... WHERE username = ?` |
| `find_booking` | `int` | `Booking \| None` | read every line, search | `SELECT ... WHERE booking_id = ?` |
| `read_bookings` | | `list` | read every line | `SELECT * FROM bookings` |
| `add_booking` | `Booking` | `int` | find the highest number, append | `INSERT`, and ask for `lastrowid` |
| `update_booking` | `Booking` | `bool` | rewrite the whole file | `UPDATE ... WHERE booking_id = ?` |

The set of method names, with what each takes and returns, is called an
**interface**. The pages depend on the interface, not on the class behind
it. That is what the three layers in lesson 10 were for.

When you design a class that other code will lean on, decide the interface
first and carefully. You can change what is behind it as often as you like.

## 2. The four SQL sentences

CRUD again, one sentence for each letter.

| | SQL | Python gets back |
|---|---|---|
| **C** | `INSERT INTO users (username, name) VALUES (?, ?)` | `cursor.lastrowid`: the number of the new row |
| **R** | `SELECT * FROM users WHERE username = ?` | a list of rows |
| **U** | `UPDATE users SET name = ? WHERE username = ?` | `cursor.rowcount`: how many rows changed |
| **D** | `DELETE FROM users WHERE username = ?` | `cursor.rowcount`: how many rows went |

Read each one aloud. SQL was designed to be read as English.

- `INSERT INTO` *table* `(`*columns*`) VALUES (`*values*`)`. The columns and
  the values are matched by position, first to first.
- `SELECT` *columns* `FROM` *table* `WHERE` *condition*. `*` means every
  column. With no `WHERE` you get every row.
- `UPDATE` *table* `SET` *column* `= value WHERE` *condition*.
- `DELETE FROM` *table* `WHERE` *condition*.

**The `WHERE` on an `UPDATE` or a `DELETE` is the most important word you
will type.** Leave it off and the sentence applies to **every row in the
table**. `UPDATE users SET name = 'Gerard'` renames everybody. `DELETE FROM
bookings` empties the table. The database does exactly what it is told and
does not ask "are you sure". Do the first TRY in `database.py`, on a
database you can afford to lose. Then, for the rest of your career, write
the `WHERE` first.

## 3. Two helpers do all the plumbing

Every method in the class is one call to one of these:

| Helper | For | Returns |
|---|---|---|
| `self.run(sql, values)` | SQL that changes things | the cursor, for `rowcount` and `lastrowid` |
| `self.fetch(sql, values)` | SQL that reads | a list of rows |

Connect, execute, commit, close: written once, in `run`. Look back at
lesson 12's `file_store.py`, where every method opened the file itself.

`run` contains one new word:

```python
try:
    cursor = connection.execute(sql, values)
    connection.commit()
    return cursor
finally:
    connection.close()
```

`finally` means "do this on the way out, whatever happened". If the
database refuses the change, the error still travels up to whoever called,
and the connection is closed first.

## 4. The question marks, and SQL injection

Here is the wrong way to write `find_user`, and it is the way most people
write it first:

```python
sql = "SELECT * FROM users WHERE username = '" + username + "'"      # NEVER
```

It works for `gerard`. Now suppose somebody types this into the username
box:

```
x' OR '1' = '1
```

The sentence the database receives is:

```sql
SELECT * FROM users WHERE username = 'x' OR '1' = '1'
```

`'1' = '1'` is always true, so the `WHERE` matches **every user**. The
person typed part of an SQL sentence and we glued it into ours. With a
little more effort the same trick reads every password or deletes a table.
It is called **SQL injection**, and it has been one of the most common ways
to break into websites for twenty-five years.

The right way:

```python
self.fetch("SELECT * FROM users WHERE username = ?", (username,))
```

The `?` is a placeholder. The SQL and the values travel separately, and the
database treats a value as data and nothing else. Whatever is typed is
looked for as a username, quotes and all, and is simply not found.

Three rules, with no exceptions:

- Every value that came from outside the program goes in through a `?`.
- The values are a **tuple**, in the order of the question marks.
- A tuple of one needs a comma: `(username,)`. Without it, Python sees
  brackets around a string, and sqlite3 complains that you supplied six
  values for one question mark, one for each letter of `gerard`.

`uba/securitylab` has a page that is deliberately open to this attack, for
you to try it safely.

## 5. From rows to objects, and back

The pages want `User` and `Booking` objects. The database holds rows. The
translation happens at the border, in two small methods, `user_from_row`
and `booking_from_row`, and nowhere else.

```python
connection.row_factory = sqlite3.Row      # in connect()
...
row["role"]                               # read a column by its name
```

Without that line a row is a plain tuple, and you write `row[3]` and have
to remember what 3 is. With it, you read columns by name.

Compare `booking_from_row` with the reading loop in lesson 12:

| | Text file | Database |
|---|---|---|
| Split the fields | `line.split("\|")`, by position | `row["fare"]`, by name |
| Numbers | `int(parts[5])`, every time | already an `int` |
| A bad line | checked by hand: `len(parts) != 8` | cannot exist. The table's rules refused it. |
| No driver | an empty piece | `NULL`, which arrives as `None` |

The last row is a small design decision. The app has always used `""` for
"no driver". The database's proper word is `NULL`. Changing every page to
check for `None` would have broken the promise of this lesson, so the
`Database` class translates in both directions, in the two places where
bookings cross the border.

## 6. Ask permission, or ask forgiveness

`FileStore.add_user` looked first and then wrote:

```python
if self.find_user(user.username) is not None:
    return False
# ... append the line
```

`Database.add_user` does not look. It tries, and catches the refusal:

```python
try:
    self.run("INSERT INTO users ...", (...))
except sqlite3.IntegrityError:
    return False
return True
```

The second is shorter, and it is also **more correct**. Between "look" and
"write" there is a gap. In that gap another copy of the app could register
the same username, and both would write. When the database itself refuses,
there is no gap: checking and writing are one act. This idea is the centre
of lesson 16.

## 7. What the database gave us for free

Go back to the list at the end of lesson 12 and tick them off.

| Fault in lesson 12 | Now |
|---|---|
| Deleting a user leaves their bookings pointing at nobody | The foreign key refuses the delete. Try it. |
| `file_store.py` says everything twice | `run` and `fetch` hold the repeated part |
| Every click reads a whole file | `WHERE` on a primary key is a lookup, not a search |
| Every change rewrites a whole file | one row is changed where it lies |
| A crash while writing empties the file | a change is committed completely or not at all |
| A `\|` in a name breaks the file | there is no separator. The rule is gone from `validation.py`. |
| The model knew how to write itself as a line | `to_line()` is gone from `models.py` |

And the ones still standing:

| Fault | Fixed in |
|---|---|
| A booking has a date and no time | lesson 15 |
| Two drivers can accept the same ride | lesson 16 |
| A driver can take two rides at once | lesson 16 |
| The rules live in the pages | lesson 16 |
| Passwords are in plain text | `uba-advanced` |

## Exercises

1. Do the three TRYs at the bottom of `database.py`.
2. Each list page asks for every booking and throws most of them away in
   Python. Add a method `bookings_for_customer(username)` that uses
   `WHERE customer = ?`, and use it in `MyBookingsPage`. Then write
   `bookings_waiting()` and `bookings_for_driver(username)`.
3. Add `count_bookings(status)` using `SELECT COUNT(*) FROM bookings WHERE
   status = ?`. What does `fetch` give back for a `COUNT`?
4. The admin page adds up the completed fares with a loop. Do it in SQL:
   `SELECT SUM(fare) FROM bookings WHERE status = 'completed'`. What comes
   back when there are no completed bookings?
5. Write a small script, `import_old_data.py`, that reads lesson 12's
   `users.txt` and puts each user into the database. Run it twice. What
   should happen the second time, and does it?
6. A customer changes their phone number. Which SQL sentence is that?
   `update_user` does not do it yet. Make it.

## What is wrong with this version

A driver opens **Rides waiting** and sees this:

```
#7  2026-12-25  Chaguanas to Arima  TT$90  pending  for gerard
```

On the 25th. At what time? We never asked. Every booking in the system has
a date and no time, and the table was built without a column for one.

Next: [lesson15_alter_table](../lesson15_alter_table/).
