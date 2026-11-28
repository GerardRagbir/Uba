# Lesson 12 - bookings

The menus were empty. This lesson fills them. A customer books a ride, a
driver accepts it and completes it, and the admin sees everything. It is the
whole of the `uba-basic` app, in a window, built from the classes of the
last eleven lessons.

There is very little that is new here. That is the lesson. If the pieces
were designed well, the big feature is mostly assembly.

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

Use it as all three kinds of user before you read any code, with
`data/bookings.txt` open beside the app:

1. Log in as `gerard` (`pax123`) and book a ride. Find the new line in the
   file.
2. Log out. Log in as `kwame` (`drive123`), open **Rides waiting**, and
   accept it. Look at the line again. Two pieces changed.
3. Open **My trips**, click the trip, and click **Who is the customer?**
4. Mark the trip completed.
5. Log in as `admin` (`admin123`) and open **All bookings**.

## What changed from lesson 11

| File | What happened |
|---|---|
| `places.py` | **New.** The destinations and their fares. |
| `data/bookings.txt` | **New.** One line for each booking. |
| `models.py` | A `Booking` class. |
| `file_store.py` | Read, find, add and update for bookings. |
| `validation.py` | `check_trip` and `check_date`. |
| `pages/base_page.py` | `add_dropdown`. |
| `pages/customer_page.py` | The menu, and two new pages: book a ride, my bookings. |
| `pages/driver_page.py` | The menu, and two new pages: rides waiting, my trips. |
| `pages/admin_page.py` | A new page: all bookings. |
| `app.py` | A larger window. Nothing else. |
| `login_page.py`, `register_page.py`, `account_page.py`, `style.py`, `widgets.py`, `paths.py`, `main.py` | Not changed. |

Read the last row again. Seven files did not need to know that bookings had
been invented.

## 1. The thinking behind `Booking`

The four questions from lesson 11:

| Question | Answer |
|---|---|
| What is it? | One ride that somebody asked for. |
| What does it know? | its number, who asked, from where, to where, which day, the fare, how far along it is, who is driving |
| What can it do? | write itself as a line, describe itself |
| Who does it work with? | nobody. It holds usernames, not `User` objects. |

That last answer deserves a closer look.

```python
self.customer = customer      # "gerard", the username. Not a Customer object.
self.driver = driver          # "kwame", or "" until somebody accepts
```

A booking does not contain a customer. It **points at** one, by username.
When the driver's page needs the customer's phone number, it follows the
pointer:

```python
customer = self.app.store.find_user(booking.customer)
```

Why not hold the whole `Customer`? Because a booking has to be written as a
line in a file, and you cannot write an object into the middle of a line.
You can write the one thing that identifies it. A value used this way is
called a **key**. Hold on to the word. Lesson 13 is built on it.

## 2. The life of a booking

A booking has a `status`, which is one of four words:

```mermaid
flowchart LR
    P["pending"] -- "a driver accepts" --> A["accepted"]
    A -- "the driver completes it" --> C["completed"]
    P -- "the customer cancels" --> X["cancelled"]
```

Each arrow is one method in a page, and the check at the top of that method
is what forbids every other move:

| Arrow | Method | The check that guards it |
|---|---|---|
| pending to accepted | `WaitingPage.accept_clicked` | `booking.status != "pending"` |
| accepted to completed | `MyTripsPage.complete_clicked` | `booking.status != "accepted"` |
| pending to cancelled | `MyBookingsPage.cancel_clicked` | `booking.status != "pending"` |

Find the three. Then try to cancel a booking that a driver has accepted,
and find the line that stops you.

A booking is never deleted. Cancelling is an **Update**. That is the answer
to the question from lesson 10. The business wants to know that a ride was
asked for and called off. Delete the line and that knowledge is gone.

## 3. Every action is the same four steps

Open `cancel_clicked`, `accept_clicked` and `complete_clicked` side by
side. They are the four steps from lesson 9, with the last one from lesson
11 added:

1. **read** which row was clicked
2. **check**: is there a row, does the booking still exist, is it in the
   right status
3. **change** the object and **save** it through the store
4. **draw the page again**

Step 2 has a detail worth noticing:

```python
booking = self.app.store.find_booking(self.bookings[row].booking_id)
```

The page already has the booking, in `self.bookings`. It asks the store for
it again anyway. The copy on the page was read when the page was drawn,
perhaps minutes ago. In that time a driver may have accepted the ride.
**What is on the screen is a photograph, not a window.** Before you change
something, look at it again.

## 4. One loop, three pages

Compare the loops that fill the three lists:

```python
if booking.customer == self.app.user.username:     # customer: mine
if booking.status == "pending":                    # driver: anybody's, waiting
if booking.driver == self.app.user.username:       # driver: the ones I took
(no if)                                            # admin: everything
```

The pages are the same page with a different question. When you see that,
you are close to seeing a parent class. Exercise 6 asks you to write it.

## 5. The booking form

**A dropdown cannot be wrong.** The pickup and destination are chosen from
a list (`ttk.Combobox`, with `state="readonly"`), not typed. There is
nothing to misspell, so there is nothing to validate except "did you choose
one". Whenever the answer must be one of a known few, do not offer a text
box. Compare lesson 8, where typing `arima` with a small letter gave the
wrong answer.

**The fare is looked up, not read.** The form shows the fare as soon as a
destination is chosen. When the button is clicked, the program looks the
fare up again with `fare_to(destination)`. It never reads the number back
off the screen. Money is worked out by the program from things the user
cannot alter.

**A check on two answers together.** `check_trip(pickup, destination)`
refuses the same place twice. Each answer is fine alone. The pair is wrong.

**The first `try` and `except`.**

```python
try:
    day = datetime.strptime(text, "%Y-%m-%d").date()
except ValueError:
    return "Please write the date as year-month-day, like 2026-12-25."
```

Until now, a function that could not do its job returned something special:
`None`, `False`, `""`. Some functions do not. When `strptime` is given text
that is not a date, it **raises** an error, and an error stops your method
where it stands.

`try` means "attempt this". `except ValueError` means "if that kind of error
happens, run these lines and carry on". Three rules:

- Always **name the error** you expect. A bare `except:` hides your own
  typing mistakes as well.
- Put **as little as possible** inside the `try`. One line here.
- Use it for things outside your control: what a user typed, a file that
  may be missing, and from lesson 14, a database that says no.

**Why the date is `year-month-day`.** Dates written this way sort correctly
as plain text: `"2026-12-05"` comes before `"2026-12-25"`. Written the way
we say them, `"25/12/2026"` and `"05/01/2027"`, they do not. It is an
international standard, ISO 8601, and it is what a database expects.

## 6. Who gives a booking its number?

```python
booking = Booking(0, self.app.user.username, pickup, destination, ...)
number = self.app.store.add_booking(booking)
```

The page makes the booking with the number `0`. The store replaces it with
the real one and hands it back. Only the store can know which numbers are
taken, so only the store may choose.

It uses "one more than the highest so far". `uba-basic` used the length of
the list, and its guide asked what would break. The answer: remove one
booking from three and the next new booking is number 3, which already
exists.

## Exercises

1. Do the TRYs at the bottom of `file_store.py`.
2. On the customer menu, show how many bookings the customer has, and how
   many of them are pending.
3. Let a driver **release** a ride they accepted, so that it goes back to
   pending. Two things about the booking must change. What are they?
4. Refuse a booking more than 30 days ahead. Which file does the rule
   belong in?
5. Give the admin a button to cancel any booking that is not completed.
6. `MyBookingsPage`, `WaitingPage`, `MyTripsPage` and `AllBookingsPage`
   each build a list from a loop. Write a parent class `BookingListPage`
   with a method `wanted(booking) -> bool` that each child overrides, and
   rebuild the four on it.
7. Add a place to `places.py`. How many other files had to change?

## What is wrong with this version

Be ready to discuss these. They are the reason the next four lessons exist.

- **Two drivers can accept the same ride.** Start the app twice. Log in as
  `kwame` in one window and `shiva` in the other. Open **Rides waiting** in
  both, then accept the same ride in both. Each window checked, each saw
  "pending", and each saved. Look in the file: who got it? Did the other
  driver find out?
- **A driver can accept two rides for the same day**, or ten.
- **A customer can book the same ride twice** by clicking twice.
- **A booking has a date and no time.** A driver has no idea when to turn
  up. We missed that. It will be put right in lesson 15, and putting it
  right is the lesson.
- **Deleting a user leaves their bookings behind**, pointing at a username
  that no longer exists. Delete `gerard` as admin and look at All bookings.
- **`file_store.py` says everything twice.** The booking methods are the
  user methods with the names changed.
- **Every click reads a whole file**, and every change rewrites one. With
  ten thousand bookings, listing "my bookings" reads ten thousand lines to
  show three.
- **The rules live in the pages.** If we ever add a second kind of screen,
  each rule must be written again.

A text file was the right place to start, because you can open it and see
everything. It is the wrong place to stay.

Next: [lesson13_sqlite_tables](../lesson13_sqlite_tables/).
