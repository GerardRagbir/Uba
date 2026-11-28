# Lesson 16 - safe bookings: collisions and cancellations

One fault has been on the list since lesson 12 and has survived three
lessons of database work: **two drivers can accept the same ride.** Now
that bookings have a time, there are two more like it. A driver can be
booked twice for the same hour, and a customer can book the same hour
twice.

All three are the same kind of problem. Two things want the same slot, and
only one can have it. That is a **collision**. This lesson shows the
mistake that lets collisions through, and the two tools that stop them.

## Run it

Before the app, run the experiment:

```
python two_drivers.py            Windows
python3 two_drivers.py           Mac and Linux
```

Read its output with the file open beside it. The first section, THE OLD
WAY, tells two drivers "you accepted it". The second, THE NEW WAY, tells
one yes and one no.

Then the app:

```
python main.py            Windows
python3 main.py           Mac and Linux
```

Now make the collision by hand. **Start the app twice**, in two terminals,
so that you have two windows.

1. In either window, log in as `gerard` and book a ride. Log out.
2. In window one, log in as `kwame`. In window two, log in as `shiva`.
3. Open **Rides waiting** in both. Both show the ride.
4. Click **Accept** in window one. Then click **Accept** in window two.

Window two says the ride is no longer waiting. Do the same thing in
`lesson15_alter_table` and both drivers are told yes.

## What changed from lesson 15

| File | What happened |
|---|---|
| `database.py` | `update_booking` is **deleted**. Five new methods, one for each move a booking can make. Two unique indexes in `upgrade_tables`. `add_booking` can now refuse. |
| `pages/driver_page.py` | Each action is one call to the store. A driver can give a ride back. A **Look again** button. |
| `pages/customer_page.py` | A customer can cancel an accepted ride as well as a pending one, and is asked first. |
| `pages/admin_page.py` | The admin can cancel any live booking. |
| `two_drivers.py` | **New.** The experiment. Not part of the app. |
| everything else | Not changed. |

## 1. The mistake: look, then write

Here is the driver's accept from lesson 15. Nothing in it is wrong, line by
line.

```python
booking = self.app.store.find_booking(number)       # 1. LOOK
if booking.status != "pending":                     # 2. decide
    return
booking.status = "accepted"                         # 3. WRITE
booking.driver = self.app.user.username
self.app.store.update_booking(booking)
```

The fault is not in a line. It is in the **gap** between line 1 and line 3.
Two windows can both do step 1 before either does step 3:

```mermaid
sequenceDiagram
    participant K as kwame's window
    participant D as database
    participant S as shiva's window
    K->>D: is booking 7 pending?
    D-->>K: yes
    S->>D: is booking 7 pending?
    D-->>S: yes
    K->>D: set booking 7 to accepted, driver kwame
    S->>D: set booking 7 to accepted, driver shiva
    Note over K,S: Both were told yes. The database says shiva.
```

Each driver looked, saw the truth, and acted on it. By the time the second
one wrote, what they had seen was no longer true. This is called a **race
condition**: the result depends on who gets there first, and nobody is told
they lost.

The gap is not a thousandth of a second. A driver opens the list, reads it,
answers the phone, and clicks a minute later. The gap is as long as a
person takes.

You have met this already. Lesson 12 said "what is on the screen is a
photograph, not a window" and read the booking again before changing it.
That made the gap smaller. It did not close it. **Looking again can never
close the gap, however late you look.** Something else is needed.

## 2. Tool one: check and change in a single sentence

```python
cursor = self.run(
    "UPDATE bookings SET status = 'accepted', driver = ? "
    "WHERE booking_id = ? AND status = 'pending'",
    (driver, booking_id))

if cursor.rowcount == 0:
    return "That ride is no longer waiting. Another driver may have taken it."
```

Look at the `WHERE`. It does not only say *which* booking. It says which
booking **and what state it must be in**.

- If the booking is still pending, the sentence matches one row, changes
  it, and `rowcount` is 1.
- If somebody got there first, the booking is no longer pending. The
  sentence matches nothing, changes nothing, and `rowcount` is 0.

The check and the change are now **one act**. The database does a single
sentence all at once, and takes sentences from different windows one at a
time. There is no gap, because there are no longer two steps.

We do not ask "may I?" and then act. We act on a condition, and then ask
"did it happen?". `rowcount` is the answer.

Every method at the bottom of `database.py` is built this way:

| Method | The `WHERE` insists on |
|---|---|
| `accept_booking(id, driver)` | the booking is **pending** |
| `complete_booking(id, driver)` | it is **accepted**, and **by this driver** |
| `release_booking(id, driver)` | it is **accepted**, and **by this driver** |
| `cancel_booking(id, customer)` | it is **pending or accepted**, and belongs to **this customer** |
| `cancel_any_booking(id)` | it is **pending or accepted** |

Notice "by this driver" and "this customer". The same `WHERE` that stops
collisions also stops one person acting on another's booking. In lesson 15
that depended on each page only *showing* you your own bookings. Now the
sentence cannot do it at all.

## 3. Tool two: a rule the database keeps

The first tool protects one row. "A driver cannot have two rides at 09:00"
is about **two different rows**. No `WHERE` on one row can see the other.

For that there is the unique index:

```sql
CREATE UNIQUE INDEX IF NOT EXISTS one_ride_per_driver_at_a_time
ON bookings (driver, pickup_date, pickup_time)
WHERE status = 'accepted' AND pickup_time != ''
```

Read it as a sentence: *no two accepted bookings may have the same driver,
date and time.* It is the last kind of SQL sentence in the course.

It is the same idea as `PRIMARY KEY` in lesson 13, which said no two users
may have the same username. Here the thing that must be unique is a
combination of three columns, and only among rows of one kind.

When a driver tries to accept a second ride for an hour they already have,
the `UPDATE` would create a second row with the same three values. The
database refuses, and Python receives `sqlite3.IntegrityError`:

```python
try:
    cursor = self.run("UPDATE bookings SET status = 'accepted', driver = ? ...")
except sqlite3.IntegrityError:
    return "You already have a ride at that date and time."
```

The `WHERE` on the index does a great deal of work:

| Part | Why |
|---|---|
| `status = 'accepted'` | Only live rides count. Once a ride is completed or cancelled it drops out of the rule, and **the driver is free again without any code of ours**. |
| `pickup_time != ''` | Bookings from before lesson 15 have no time. They are left out, or every old booking on the same day would clash. Old data, again. |

There is a second index, for the customer: no two live bookings with the
same customer, date and time. That is what makes a double click on **Book
this ride** produce one booking, not two.

### A rule cannot be switched on over data that breaks it

Suppose a database from lesson 15 already holds a driver with two rides at
09:00. The database will refuse to create the index. `add_rule` catches
that, prints what happened, and lets the app start without the rule. This
is the same lesson as the default in lesson 15: **new rules meet old data.**
Always ask what is already in the table.

## 4. Why not just check in Python first?

It is tempting to write this:

```python
if self.driver_is_busy(driver, date, time):     # look
    return "You already have a ride then."
self.run("UPDATE ...")                          # write
```

That is section 1 again: look, then write, with a gap. It would catch the
ordinary case and miss the collision.

A look-first check is still worth having for one reason: it lets you give a
more helpful message earlier. But it is a courtesy, not the protection.

| | A check in the page | A rule in the database |
|---|---|---|
| Stops ordinary mistakes | yes | yes |
| Stops two windows colliding | **no** | yes |
| Covers a page somebody writes next year | no | yes |
| Gives a friendly message | yes | only if you catch the error and write one |

The same two layers as lesson 13: the form is polite, the database is
strict.

## 5. Cancellations

Cancelling looks like the simplest action in the app, and it carries the
most decisions. Here they are, with what we chose.

| Question | Our answer | Where it is written |
|---|---|---|
| Is a cancelled booking deleted? | No. It becomes `cancelled`. History is kept. | every cancel is an `UPDATE` |
| Who may cancel? | The customer, their own. The admin, anybody's. | `AND customer = ?` |
| In which states? | Pending or accepted. Never completed. | `AND status IN ('pending', 'accepted')` |
| What happens to the driver's hour? | It is free again, at once. | the index only counts accepted rides |
| Is the driver's name kept on the row? | Yes, as a record of who had it. | the `UPDATE` does not touch `driver` |
| Can a driver back out? | Yes. The ride goes back to **pending**, not cancelled: the customer still wants it. | `release_booking` |
| Is the customer asked "are you sure"? | Yes. It cannot be undone. | `messagebox.askyesno` in the page |

The life of a booking, as it now stands:

```mermaid
flowchart LR
    P["pending"] -- "accept_booking" --> A["accepted"]
    A -- "complete_booking" --> C["completed"]
    A -- "release_booking" --> P
    P -- "cancel_booking" --> X["cancelled"]
    A -- "cancel_booking" --> X
```

Compare it with the diagram in lesson 12. There are two new arrows. And
look at what is missing from the code: `update_booking`, which would let
anybody draw any arrow they liked, is gone. **Each arrow is one method, and
there is no method for an arrow that is not in the diagram.** The safest
rule is the one that there is no way to break.

Each of those answers is a business decision, not a programming one. A real
taxi firm would add more: no cancelling in the last hour, a fee, a message
to the driver. Exercise 3 asks you to add the first.

## 6. The rules moved

Lesson 12 ended with "the rules live in the pages". Open `driver_page.py`
here and in lesson 15, side by side. The page no longer knows what makes a
booking acceptable. It asks, and is told `""` or the reason:

```python
problem = self.app.store.accept_booking(booking.booking_id, self.app.user.username)
if problem != "":
    self.show_problem(problem)
    return
```

The same `""`-or-a-message shape as `validation.py`, so the page handles
both the same way. A second kind of screen (a website, a phone app) would
call the same five methods and get the same rules without anybody writing
them again.

One honest note. In lesson 10 the store answered only `True` or `False`
and the page chose the words. These methods return the words. That was a
choice. There are several reasons an accept can fail, and a `bool` cannot
say which. The alternative is to return a short code such as `"taken"` or
`"busy"` and let each page turn it into a sentence. That is cleaner when
the app must speak more than one language, and more typing when it does
not.

## 7. The list is still a photograph

The collision is safe. The driver's list is still out of date the moment
it is drawn. We have not fixed that, and for an app like this it does not
need fixing. A stale list is harmless once acting on it is safe: the worst
that happens is a polite "that ride is no longer waiting".

The **Look again** button redraws the page. Making it refresh itself is
exercise 5.

## What "one at a time" means

The database takes writing sentences one at a time, even from different
programs. While one is being written, another waits its turn. sqlite3 waits
up to five seconds, and then gives up with `database is locked`. You will
not see that in this app. If you ever do, it means something is holding a
connection open without committing.

When several changes must succeed or fail **together**, databases have
**transactions**. We have not needed one, because each of our actions is a
single sentence, and a single sentence is already all-or-nothing. When you
meet "take the money from one account and add it to another", that is two
sentences, and that is what a transaction is for.

## Exercises

1. Do the TRYs at the bottom of `database.py` and `two_drivers.py`.
2. A driver completes a ride that is booked for next week. Should that be
   allowed? Add the condition to the `WHERE` of `complete_booking`.
3. Refuse a customer's cancellation in the last hour before the ride. Where
   does the rule go: the page, `validation.py`, or the `WHERE`? Argue for
   your choice.
4. Our time rule only catches the very same hour. A driver can accept
   09:00 in Port of Spain and 10:00 in San Fernando. How would you say "a
   ride takes two hours"? This is hard. Start by writing the rule in
   English.
5. Make the waiting list refresh itself every ten seconds. Look up
   `after` in the tkinter documentation. What should happen to the row the
   driver has clicked?
6. Add a `cancelled_by` column (lesson 15 showed you how) that records
   `customer`, `driver` or `admin`.
7. Count how many rides each driver has completed, in one SQL sentence.
   Look up `GROUP BY`.

## Things this version does not do well

Be ready to discuss these.

- **Passwords are still stored as plain text.** `uba-advanced` shows the
  fix: a hash and a salt.
- **Every list page reads every booking** and filters in Python. Exercise 2
  of lesson 14 was the fix.
- **Nobody is told when something changes.** A customer whose ride is
  accepted or given back finds out by looking.
- **The fare only depends on the destination**, as it has since
  `uba-basic`.
- **One computer.** Two windows can share the file. Two computers cannot.
  That needs a database server and a network, and it is where `uba` goes.

## Where you are

The app is finished. Customers book, drivers drive, admins look after it,
the data is safe, and nobody can be in two places at once.

We built it from the bottom up, one small piece at a time. That is a good
way to learn and a poor way to design. The next lesson goes back to the
beginning and asks: if you were handed "build a taxi booking app" on a
blank page, how would you get from that sentence to these classes?

Next: [lesson17_uml_to_code](../lesson17_uml_to_code/).
