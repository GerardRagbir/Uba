# Lesson 17 - from diagrams to code

For sixteen lessons we built the app from the bottom up: a window, then a
label, then a class, one small step at a time. You never had to hold the
whole design in your head, because I had already done that for you.

On a real project nobody has. You are handed one sentence, "build us a taxi
booking app", and a blank page. This lesson goes back to that blank page
and shows how to get from the sentence to the classes you now know, using
three kinds of diagram:

| Diagram | The question it answers | It becomes |
|---|---|---|
| **Use case** | Who uses it, and what can each of them do? | the roles, the menus, the pages |
| **Activity** | What are the steps of one of those things, and where can it go wrong? | the methods behind the buttons, and their `if`s |
| **Class** | What things does the program need to know about, and what do they know? | the classes, their attributes and methods, the tables |

You can read this lesson at any point after lesson 12. It will mean most
now, because you know where every piece ends up.

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

There is no window. `main.py` is the three diagrams below turned into about
a hundred lines: the first program you could write from them, before any
screen or database exists.

## Step 0. Start with the words

Here is the brief, as a client might give it:

> UBA is a taxi company. A **customer** should be able to **register**,
> **log in** and **book a ride** from one **place** to another on a **date**
> and at a **time**, and see the **fare** before they commit. They can **see
> their bookings** and **cancel** one. A **driver**, who has a **vehicle**,
> can **see the rides that are waiting**, **accept** one, and **mark it
> completed**. An **admin** can **see all the users and bookings**.

Read it twice with two colours of pen.

**Underline the nouns.** They are things. Each one will be a class, an
attribute of a class, or nothing.

**Underline the verbs.** They are actions. Each one will be a use case, and
later a method.

| Noun | What it became | Why |
|---|---|---|
| customer, driver, admin | classes: `Customer`, `Driver`, `Admin` | each has its own data or its own things to do |
| (all three are people with an account) | a parent class: `User` | what they share is written once |
| booking, ride | a class: `Booking` | it has several pieces of data and a life of its own |
| place | text, from a list in `places.py` | a place only has a name and a fare. Not enough to be a class. |
| date, time, fare | attributes of `Booking` | each is one value that belongs to a booking |
| vehicle | an attribute: `Driver.plate` | we only ever need its plate. See section 5. |
| taxi company | nothing | there is only one, and the program never needs to tell two apart |

That table is the first design decision of the project, and none of it is
obvious. The test for "class or attribute" is: **does it have several
pieces of information of its own, or things it can do?** A fare is a number.
A booking is eight things and four states.

## Step 1. The use case diagram: who can do what

Stick figures are **actors**: kinds of people who use the system. Ovals are
**use cases**: things an actor can get done.

```mermaid
flowchart LR
    cu(("Customer"))
    dr(("Driver"))
    ad(("Admin"))

    cu --> u1(["Register"])
    cu --> u2(["Log in"])
    dr --> u2
    ad --> u2
    cu --> u3(["Book a ride"])
    cu --> u4(["See my bookings"])
    cu --> u5(["Cancel a booking"])
    dr --> u6(["See rides waiting"])
    dr --> u7(["Accept a ride"])
    dr --> u8(["Complete a trip"])
    dr --> u9(["Give a ride back"])
    ad --> u10(["See all bookings"])
    ad --> u11(["See all users"])
    ad --> u5
    cu --> u12(["Change my details"])
    dr --> u12
    ad --> u12
```

### Turning it into code

| In the diagram | In the code | Example |
|---|---|---|
| An **actor** | a class in `models.py`, and a menu page | `Customer`, `CustomerMenu` |
| An **oval** | a button on a menu, a page class, and one or more store methods | "Book a ride": the button, `BookRidePage`, `add_booking` |
| A **line** from an actor to an oval | that button is on that actor's menu | `CustomerMenu` has **Book a ride**. `DriverMenu` does not. |
| An oval with **several actors** | a page all of them can open, which may only use what they all have | "Change my details": `AccountPage`, which only uses `User` things |
| An oval with **one actor** | a page only that role can reach | `WaitingPage`, reached only from `DriverMenu` |

Open `app.py` and find `MENUS`. It is the left-hand column of the diagram:

```python
MENUS = {
    "customer": CustomerMenu,
    "driver": DriverMenu,
    "admin": AdminMenu,
}
```

Then open `pages/customer_page.py` and read `CustomerMenu.build`. Each
`add_button` is one line leaving the Customer figure.

**Use the diagram as a checklist.** Every oval must have a button
somewhere. Every button must be an oval. Hold this diagram against lesson
12 and you will find that "Give a ride back" has no button there. It was
an exercise in that lesson, and became `release_booking` in lesson 16.

The diagram also tells you what **not** to build. No line joins Driver to
"See all users", so no driver page shows them.

## Step 2. The activity diagram: the steps of one use case

A use case diagram says *that* a customer can book a ride. An activity
diagram says *how*: every step, every decision, every way out.

Rounded boxes are **actions**. Diamonds are **decisions**, with one arrow
out for each answer. Here is "Book a ride". The letters match the comments
in `main.py`.

```mermaid
flowchart TD
    start(("start")) --> A["A. Customer chooses pickup,<br/>destination, date and time"]
    A --> B{"B. Are the two<br/>places different?"}
    B -- no --> P["Show the problem"]
    B -- yes --> C{"C. Is the date real,<br/>and not in the past?"}
    C -- no --> P
    C -- yes --> D{"D. Is the customer free<br/>at that date and time?"}
    D -- no --> P
    D -- yes --> E["E. Work out the fare"]
    E --> F["F. Save the booking as pending"]
    F --> G["G. Show My bookings"]
    P --> A
    G --> finish(("end"))
```

### Turning it into code

| In the diagram | In the code |
|---|---|
| The **start** | a button's `command`: the method begins when it is clicked |
| An **action** | one or two lines |
| A **decision** | an `if` |
| The **"no" arrow** to "Show the problem" | `self.show_problem(...)` and `return` |
| The **"yes" arrow** | carrying on to the next line |
| The **arrow back** to A | nothing to write. The form is still on the screen, so the customer simply tries again. |
| The **end** | the last line of the method |

Now read `book_clicked` in `lesson16_safe_bookings/pages/customer_page.py`
with the diagram beside it:

```python
def book_clicked(self) -> None:
    pickup = self.pickup_box.get()                                  # A
    destination = self.destination_box.get()
    pickup_date = self.date_box.get().strip()
    pickup_time = self.time_box.get()

    problem = validation.check_trip(pickup, destination)            # B
    if problem != "":
        self.show_problem(problem)
        return

    problem = validation.check_date(pickup_date)                    # C
    if problem != "":
        self.show_problem(problem, self.date_box)
        return
    ...
    booking = Booking(0, self.app.user.username, pickup, destination,
                      pickup_date, fare_to(destination),            # E
                      pickup_time=pickup_time)
    number = self.app.store.add_booking(booking)                    # F, and D
    if number == 0:
        self.show_problem("You already have a ride booked ...")
        return

    self.app.show_page(MyBookingsPage)                              # G
```

**The diagram is the method.** The "four steps of every form" from lesson 9
(read, check, check, act) are an activity diagram with the boxes named.
Once you can draw the diagram, writing the method is copying.

Two things the diagram shows that are easy to miss in code:

- **Every diamond needs both arrows.** A decision with only a "yes" arrow
  is an `if` whose failure nobody thought about. Draw the "no" and you are
  forced to decide what the user sees.
- **D is in a different place in the code.** In the diagram it is a
  question asked before saving. In the code, the saving *is* the question:
  the database refuses, and the method reads the answer. Lesson 16 was
  about why. A diagram shows the logic. The code may have a safer way of
  doing it.

### Who does each step: swimlanes

The same activity can be drawn in lanes, one for each part of the system.
The lane tells you **which file the line of code belongs in**.

```mermaid
flowchart LR
    subgraph Customer
        A["choose the trip"]
    end
    subgraph Page["Page (pages/)"]
        R["read the boxes"]
        S["show the problem,<br/>or the result"]
    end
    subgraph Checks["Checks (validation.py)"]
        B["places differ?<br/>date real?"]
    end
    subgraph Store["Store (database.py)"]
        F["customer free?<br/>save as pending"]
    end
    A --> R --> B --> F --> S
```

That is the layer picture from lesson 10, arrived at from the other
direction. If a step is in the Store lane and you find yourself writing it
in a page, stop.

## Step 3. The state diagram: the life of one thing

An activity diagram follows one **action**. A state diagram follows one
**object** through its whole life. You have seen this one since lesson 12.

```mermaid
stateDiagram-v2
    [*] --> pending: book a ride
    pending --> accepted: accept
    accepted --> completed: complete
    accepted --> pending: give back
    pending --> cancelled: cancel
    accepted --> cancelled: cancel
    completed --> [*]
    cancelled --> [*]
```

| In the diagram | In the code |
|---|---|
| A **state** | a value of `booking.status`, and a word in the `CHECK` of the table |
| An **arrow** | one method in `database.py` |
| The state an arrow **leaves from** | the `AND status = '...'` in that method's `WHERE` |
| An arrow that **is not there** | a move with no method. It cannot happen. |

The first arrow is `add_booking`. Every other arrow is one of the methods
at the bottom of `database.py`, and the two cancel arrows share one. Draw
this diagram for anything that has a `status`, before you write a line.

## Step 4. The class diagram: what the program knows

Each box is a class, in three parts: its name, what it **knows**
(attributes), and what it **can do** (operations).

```mermaid
classDiagram
    class User {
        +username: str
        +password: str
        +name: str
        +role: str
        +check_password(password) bool
        +describe() str
    }
    class Customer {
        +phone: str
        +describe() str
    }
    class Driver {
        +plate: str
        +describe() str
    }
    class Admin
    class Booking {
        +booking_id: int
        +pickup: str
        +destination: str
        +pickup_date: str
        +pickup_time: str
        +fare: int
        +status: str
        +describe() str
    }

    User <|-- Customer
    User <|-- Driver
    User <|-- Admin
    Customer "1" --> "0..*" Booking : makes
    Driver "0..1" --> "0..*" Booking : drives
```

### Turning it into code

| In the diagram | In Python | In the database |
|---|---|---|
| A **box** | `class Booking:` | a table: `bookings` |
| An **attribute**, `+fare: int` | `self.fare = fare` in `__init__`, and a parameter `fare: int` | a column: `fare INTEGER` |
| An **operation**, `+describe() str` | `def describe(self) -> str:` | nothing. Tables hold data, not behaviour. |
| A **hollow arrow**, `User <\|-- Customer` | `class Customer(User):` and `super().__init__(...)` | a `role` column, and columns only some rows use |
| An attribute **repeated in a child**, `describe()` | the child overrides the method | |
| A **plain line**, Customer to Booking | `self.customer = customer`, holding the username | a foreign key: `customer TEXT REFERENCES users (username)` |
| **`1` and `0..*`** on that line | one customer, any number of bookings: the *booking* holds the customer | the key is on the "many" side |
| **`0..1`** at the Driver end | a booking may have no driver: `self.driver = ""` | the column allows `NULL` |
| An **object**, at run time | `gerard = Customer(...)` | one row |

Read that table across the Python and database columns. It is lesson 13
again: **a class becomes a table, an attribute becomes a column, a line
becomes a key.** One diagram gives you both.

The numbers on the lines are called **multiplicity**, and they answer a
question that decides your code: *which side holds the other?* A customer
has many bookings. You could give each `Customer` a list of bookings, or
give each `Booking` one customer. A list cannot be written in one column of
a table. One username can. So the "many" side holds the key to the "one"
side.

### Classes and objects

The diagram has one box called `Booking`. The running program has as many
`Booking` objects as there are bookings, each with its own values. Run
`main.py` and look at the bottom: one `Customer` class, one object called
`gerard`.

```mermaid
flowchart LR
    subgraph "Class (the pattern, drawn once)"
        C["Booking<br/>booking_id, customer, status, ..."]
    end
    subgraph "Objects (made while the program runs)"
        O1["booking 7<br/>gerard, pending"]
        O2["booking 8<br/>gerard, accepted"]
        O3["booking 9<br/>ria, completed"]
    end
    C -. "Booking(...)" .-> O1
    C -. "Booking(...)" .-> O2
    C -. "Booking(...)" .-> O3
```

### The classes that are not in the diagram

The diagram shows `User` and `Booking`. The app also has `App`, `BasePage`,
`LoginPage`, `Database`, `Style`. Where are they?

A class diagram drawn from the brief shows the **problem**: the things the
taxi company talks about. Those are the models. The other classes are the
**solution**: they exist because we chose tkinter and sqlite3. A website
built from the same brief would have the same `User` and `Booking` and none
of the others.

Draw the problem first. It changes least.

## Step 5. The same problem, thought through differently

There was never one right design. Here are five places where this course
chose, what the other road was, and how to decide.

**Three classes for three roles, or one class with a role?**

```python
class Customer(User): ...          # ours        user = User(..., role="customer")    # the other
class Driver(User): ...
```

The subclasses are worth it because the roles **differ in data** (a phone,
a plate) and in behaviour (`describe`). If they differed only in what they
were allowed to do, one class with a `role` attribute would be simpler.
Every version of UBA in this repo keeps the subclasses, and from
`uba-advanced` on they are stored the way we store them: one table with a
`role` column. Use inheritance when the children really are different
shapes, not only different labels.

**Is a vehicle a class?**

The brief says a driver "has a vehicle". `uba-basic` has a `Vehicle` class
with a make, a model and seats. We kept only the plate, as text on the
`Driver`. Ours is simpler, and wrong the day a driver has two cars or the
admin needs to list vehicles. "Has a" in a brief means a line in the class
diagram. Whether the other end is a class or an attribute depends on how
much you need to know about it.

**Who cancels a booking?**

| Where the rule lives | Looks like | Verdict |
|---|---|---|
| The page (lesson 12) | `if booking.status != "pending": ...` in `cancel_clicked` | every new screen must repeat it |
| The model | `booking.cancel()` checks its own status | the rule is with the data, and still has the gap of lesson 16 |
| The store (lesson 16) | `database.cancel_booking(id, customer)` | one place, and safe against collisions |

All three work with one window. Only the last works with two. The diagram
does not tell you this. It says "cancel". Where the operation lives is a
design decision that comes from thinking about what can go wrong.

**Top down or bottom up?**

| | How | Good | Not so good |
|---|---|---|---|
| Top down | diagrams first, then code | you see the whole before you build a part | diagrams of things you have not tried are often wrong |
| Bottom up | build small pieces and join them | every step runs | you can build the wrong thing very well |

Nobody does only one. Sketch the diagrams, build the smallest piece that
runs (`main.py` in this folder), learn what the sketch got wrong, and fix
the sketch.

**How much diagram is enough?**

A diagram is a tool for thinking and for talking, not a thing to hand in
and forget. Enough is: a stranger could tell from it who uses the system,
what a booking is, and what happens when a ride is booked. Stop there. And
when the code changes, change the diagram, or throw it away. A diagram that
disagrees with the code is worse than none.

## The recipe: from a blank page

1. **Write the brief** in a paragraph. If you cannot, you are not ready.
2. **Underline nouns and verbs.** Sort the nouns into classes, attributes
   and nothing.
3. **Draw the use case diagram.** One figure for each kind of user, one
   oval for each thing they can do.
4. **Draw an activity diagram** for each oval that is more than "show a
   list". Give every diamond both arrows.
5. **Draw a state diagram** for anything with a `status`.
6. **Draw the class diagram.** Add the lines and the numbers on them.
7. **Write the models** from the class diagram, with no screen and no
   storage. Make a few objects and print them. This is `main.py`.
8. **Write the store** from the class diagram (tables) and the state
   diagram (one method for each arrow).
9. **Write the pages** from the use case diagram (which pages, on whose
   menu) and the activity diagrams (the method behind each button).
10. **Go back and fix the diagrams** where the code taught you something.

## Exercises

1. Do the three TRYs at the bottom of `main.py`.
2. UBA wants customers to **rate a driver** out of five after a completed
   trip, and drivers to see their average. Before any code:
   add it to the use case diagram, draw its activity diagram (what are the
   decisions?), and change the class diagram (a new class, or a new
   attribute? on which box?). Then say which files of lesson 16 would
   change. Then build it.
3. Draw the activity diagram for **Log in**, with every way it can fail.
   Compare it with `login_clicked`.
4. Draw the class diagram for the **solution** classes: `App`, `BasePage`,
   the pages, `Database`. Which lines are inheritance, and which are "has
   a"?
5. Pick an app you use every day. Underline the nouns and verbs in one
   sentence that describes it, and draw its use case diagram.

The root [README](../../README.md) has the same use case view for all four
versions of UBA, if you want to see how it grows.

Next: [lesson18_map_view](../lesson18_map_view/).
