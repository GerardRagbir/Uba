# UBA Taxi Booking - console version

A note from your lecturer. Read this first, then follow the trail through the code.

This is the first stage of the app, and the one every later stage is built on.
It is a taxi booking program that runs in the terminal. A passenger books a
ride, a driver accepts it and completes the trip, and an admin sets up the
drivers, vehicles and destinations.

There is no screen design, no database and no library to install. Everything
here is made from things you have already met: variables, `if`, loops, lists,
functions, classes and files. The point of the exercise is to see how those
small pieces **fit together into one working program**.

Take your time with this version. The GUI and database versions that follow
reuse these same classes, so whatever you understand here you will not have to
learn again.

## 1. Set up and run

You only need Python 3. There is nothing to install.

From inside the `uba-basic` folder:

```
python main.py            Windows
python3 main.py           Mac and Linux
```

Most of you are on Windows, so commands in this guide are shown for Windows
first. Nearly always the only difference is that first word. On Windows, `py`
also works in place of `python`.

The app shows a menu and waits for you. Type the number of your choice and
press Enter. Choose `0` to log out, and `0` again to exit.

Logins to try:

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Driver | `kwame` | `drive123` |
| Driver | `shiva` | `drive123` |
| Passenger | `gerard` | `pax123` |

Before you read any code, **use the app as all three kinds of user**:

1. Log in as `gerard` and book a ride.
2. Log out, log in as `kwame`, and accept that booking. Then complete the trip.
3. Log out, log in as `admin`, and view all the bookings.
4. Exit, then open `data/bookings.txt`. Your booking is in there.

That last step matters. Run the app again and the booking is still there,
because it was saved to the file. Variables are forgotten when a program ends.
Files are not.

## 2. What is in this folder

| File | What it is for |
|---|---|
| `models.py` | The classes. What a user, a vehicle, a destination and a booking **are**. |
| `storage.py` | Reads the text files into lists of objects, and writes the lists back. |
| `main.py` | The app itself. Every menu, every `input()` and `print()`, and all the rules. |
| `data/` | Four text files. This is where the app remembers things. |

Each file has one job. `models.py` never reads a file. `storage.py` never
prints a menu. Only `main.py` talks to the person at the keyboard. Keep an eye
on that separation, because it is what lets us swap parts out in the later
versions.

## 3. The trail - read the files in this order

Each file starts with a `STOP` comment that tells you where you came from and
where to go next. Inside the files, look for comments that start with `NOTICE`
(something worth understanding) and `TRY` (something to change and re-run).

| Stop | File | What to look for |
|---|---|---|
| 1 | `data/*.txt` | Open all four in your editor. One line is one thing. No code yet. |
| 2 | `models.py` | The classes. **Spend the most time here**, on `User` and its three children. |
| 3 | `storage.py` | How a line of text becomes an object, and how an object becomes a line again. |
| 4 | `main.py` | Start at the **bottom**, at `run()`, and work upward. |

`main.py` is the longest file, but it is five short parts, each under its own
`# ----------` heading:

| Part of `main.py` | What is in it |
|---|---|
| small helpers | `ask`, `ask_number` and the `find_...` functions. Everything else uses these. |
| login and register | Two functions. The smallest complete examples. |
| pax pages | What a passenger can do, then `pax_menu`. |
| driver pages | What a driver can do, then `driver_menu`. |
| admin pages | What an admin can do, then `admin_menu`. |

## 4. The data files

Each line in a file is one object. The fields are separated by the `|`
character. Here is one line from each file, with the name of each field
underneath:

```
pax|gerard|pax123|Gerard Ragbir|868-555-0142
role|username|password|name|phone

HDK 2210|Toyota|Axio|4|kwame
plate|make|model|seats|driver's username

Port of Spain|60
name|fare

1|gerard|Port of Spain|San Fernando|120|completed|shiva
booking number|pax|pickup|destination|fare|status|driver
```

Two things to notice.

**The files point at each other by username.** A vehicle does not hold a whole
driver. It holds the driver's username, `kwame`, and we look the driver up when
we need them. A booking does the same for its passenger and its driver.

**The users file has lines of different lengths.** A passenger's line ends with
a phone number, a driver's line ends with a permit number, and an admin's line
has neither. The first field, the role, tells the program which kind of line
it is reading. You will see this again in a moment.

You can edit these files by hand while the app is closed. To clear out your
test bookings, delete the lines in `data/bookings.txt`.

## 5. Four ideas you need

**1. A class is a pattern. An object is one thing made from it.**

```python
class Destination:                       # the pattern
    def __init__(self, name, fare):
        self.name = name
        self.fare = fare

arima = Destination("Arima", 90)         # one object made from the pattern
print(arima.fare)                        # 90
```

`__init__` runs when the object is made. `self` means "this particular
object", so `self.fare = fare` means "this destination remembers its own fare".

**2. A child class gets everything its parent has, and can add to it.**

```python
class User:                 # the parent
    ...

class Pax(User):            # a Pax IS a User, with a phone number as well
    ...
```

`Pax`, `Driver` and `Admin` all have a username, a password, a name and a
`check_password()` method, and we only wrote those once, in `User`. That is
inheritance. `super()` means "my parent's version", so
`super().__init__(username, password, name)` says "let `User` set up the parts
every user has, then I will add my own".

**3. Different objects can answer the same question in their own way.**

The admin's "View users" option is two lines:

```python
for user in users:
    user.show()
```

There is no `if` asking whether this user is a passenger or a driver. Each
object already knows what it is, and runs its own `show()`. A `Pax` prints a
phone number, a `Driver` prints a permit number. The loop does not need to care.

**4. The lists are the app. The files are only its memory.**

When the app starts, the four files are read into four lists: `users`,
`vehicles`, `destinations` and `bookings`. From then on the app works only
with the lists. Whenever a list changes, the whole list is written back to its
file straight away, so nothing is lost if the app is closed.

## 6. The one big idea: every action has the same four steps

Open `book_ride`, `cancel_booking`, `accept_booking` or `add_vehicle` in
`main.py`. They all have the same shape:

1. **ask** the user for what you need, with `ask` or `ask_number`
2. **check** the answers with `if`, and if something is wrong, print a message
   and `return`
3. **change** the list, by adding a new object or changing one that is there
4. **save** the list to its file, and tell the user what happened

Here is `cancel_booking` with the steps marked:

```python
def cancel_booking(pax):
    show_pax_bookings(pax)
    booking = find_booking(ask_number("Booking number to cancel: "))   # 1. ask
    if booking is None or booking.pax_username != pax.username:        # 2. check
        print("Booking not found.")
        return
    if booking.status != "pending":                                    # 2. check
        print("Only pending bookings can be cancelled.")
        return
    booking.status = "cancelled"                                       # 3. change
    storage.save_all(storage.BOOKINGS_FILE, bookings)                  # 4. save
    print("Booking cancelled.")
```

Notice how step 2 works. Each check that fails ends the function early with
`return`. Any line below the checks can therefore trust that everything is
fine. Once you can see those four steps in `cancel_booking`, you can read every
other function in the file.

## 7. The life of a booking

A booking has a `status`, which is one of four words. These are the only ways
it can move from one to the next:

```mermaid
flowchart LR
    P["pending"] -- "driver accepts" --> A["accepted"]
    A -- "driver completes the trip" --> C["completed"]
    P -- "passenger cancels" --> X["cancelled"]
```

Every arrow is one function in `main.py`, and the check at the top of that
function is what stops any other move. Find the three functions. Then try to
cancel a booking that has already been accepted, and find the line that stops
you.

## 8. Recipes

**Add a new option to a menu**

1. Add a `print("6. My new option")` line to the menu.
2. Add an `elif choice == "6":` that calls your function.
3. Write the function above the menu, using the four steps.

**Add a new attribute to a class** (say, an email address for a passenger)

1. In `models.py`, add it to `__init__` and to `to_line()`. Put it at the end.
2. In `storage.py`, pass the extra `parts[...]` when the object is made.
3. In `main.py`, ask for it wherever that object is created.
4. Add the new field to the end of every line already in the data file, or the
   app will crash when it starts.

Step 4 is the one everybody forgets. The class and the file must always agree.

## 9. Exercises

Start at the top. Each one is a little harder than the one before.

1. Change the welcome message that appears after logging in.
2. Add an option to the passenger menu that prints how many bookings the
   passenger has made.
3. In the driver's "My trips", show only the trips that are completed.
4. Add an option to the driver menu that prints the total of the fares from
   the driver's completed trips.
5. On the admin menu, add "View pending bookings". You should not need to
   write a new function.
6. When a passenger registers, refuse a password shorter than six characters.
7. Add an email address to `Pax`. Use the second recipe above.
8. Let a driver release a booking they accepted, so that it goes back to
   pending. What should `driver_username` become?
9. Add an admin action to remove a destination. What should happen to the
   bookings that already use it?

## 10. Things this version does not do well

Be ready to discuss these. Most of them are the reason a later version exists.

- **Passwords are stored as plain text** in `data/users.txt`. Anyone who can
  open the file can read every password.
- **The rules are mixed in with `input()` and `print()`.** The check that stops
  a passenger cancelling an accepted booking sits in the same function that
  asks the question. If we wanted a different kind of screen, could we reuse
  that check? Keep this one in mind for the GUI version.
- **Booking numbers** come from the length of the list. What breaks if a
  booking is ever deleted?
- **Everything is saved by rewriting the whole file**, even when one word
  changed. What happens when there are a million bookings?
- **A driver can accept as many bookings as they like** at the same time.
  Where would you put the check that stops this?
- **The fare only depends on the destination.** Port of Spain to Point Fortin
  costs the same as Couva to Point Fortin.
- **One bad line in a data file stops the app from starting.** Add a line that
  says `hello` to `data/vehicles.txt` and run it. Read the error message from
  the bottom up. Which line of which file failed, and why?
- **Two people cannot use it at once.** Run the app in two terminals, make a
  booking in each, then look at `data/bookings.txt`. Where did the first one
  go?
- **Nothing can be removed or corrected.** There is no way to delete a user or
  fix a spelling mistake in a name, short of editing the file by hand.

## 11. Where this goes next

In `uba-gui` we put a graphical screen on top of this app. The code in
`models.py` and `storage.py` is carried over without a single change, and only
`main.py` is replaced. When you get there, come back and compare. Every `input()` you see in
this folder becomes a text box, and every `print()` becomes a label or a table.

## 12. When things go wrong

Everybody gets stuck on the same handful of things. This section is here so
that you get stuck on them for five minutes and not for an evening. Some of it
you will not need until the later versions, which have a folder of code and a
library to install. Come back to it then.

### First, read the error from the bottom up

When Python crashes it prints a "traceback". It looks frightening and it is
the most helpful thing on your screen.

```
Traceback (most recent call last):
  File "main.py", line 11, in <module>
    bookings = storage.load_bookings()
  File "storage.py", line 83, in load_bookings
    bookings.append(Booking(int(parts[0]), parts[1], parts[2], parts[3],
ValueError: invalid literal for int() with base 10: 'hello'
```

- The **last line** says what went wrong. Read that first.
- The lines above it are the route Python took to get there, and the one
  nearest the bottom is where it actually broke.
- The file name and line number are exact. Go to that line before you do
  anything else.

Here the last line says `int()` was given `'hello'`, in `load_bookings`. So
there is a bad line in `data/bookings.txt`. No guessing was needed.

### Importing a file that sits beside yours

`main.py`, `models.py` and `storage.py` are in the same folder, so they can
import each other by name:

```python
import storage                    # then use storage.load_users()
from models import Pax, Driver    # then use Pax(...) directly
```

When this fails you get `ModuleNotFoundError: No module named 'storage'`. The
usual causes:

- You wrote `import storage.py`. Leave the `.py` off.
- The spelling or the capitals do not match the file name. `Storage` is not
  `storage`.
- The file is not in the same folder as the file you ran.
- **You gave your own file the name of something that already exists.** If you
  create a file called `random.py`, then `import random` finds *your* file and
  not Python's. Never name a file `random.py`, `math.py`, `string.py`,
  `test.py` or after a library you have installed.

### Importing from a folder, and what `__init__.py` is for

In `uba-gui` the screens live in a folder called `gui`. To reach a file inside
a folder you write the folder name, a dot, then the file name:

```python
from gui.session import Session        # gui/session.py
from gui.login_page import LoginPage   # gui/login_page.py
```

Inside that folder you will find a file called `__init__.py`. That file is a
label. It tells Python, and your editor, "this folder is a package of code
that is meant to be imported". **Put one in every folder that holds Python
code you want to import.** Recent versions of Python will often manage without
it, but not always, and many editors and tools will not. A folder that
"cannot be found" even though you can see it is very often missing this file.

`__init__.py` is allowed to be **completely empty**. Being there is its job.

It can also hold a few "pointer" lines that make importing shorter. Suppose
`gui/__init__.py` contained this:

```python
from gui.session import Session
from gui.login_page import LoginPage
```

Then every other file could write the short version:

```python
from gui import Session, LoginPage
```

The classes have not moved. `__init__.py` is only pointing at where they live,
like the directory board in the lobby of a building.

### Importing between different levels

This is the one that confuses everybody, so here is the rule to hold on to:

> **Python looks for your files starting from the folder of the file you ran**,
> not from the folder of the file doing the importing.

In `uba-gui` you run `main.py`, so every import is written as if you were
standing next to `main.py`, wherever the file doing the importing lives:

```
uba-gui/
    main.py
    models.py
    storage.py
    gui/
        __init__.py
        session.py
        pax_page.py
```

| Written in | To get | You write |
|---|---|---|
| `main.py` | a file in the folder below | `from gui.session import Session` |
| `gui/pax_page.py` | a file beside it | `from gui.session import Session` (the same) |
| `gui/pax_page.py` | a file in the folder above | `from models import Booking` |

Look at the last two rows. `pax_page.py` is inside `gui`, but it still says
`gui.session`, and it reaches *up* to `models.py` with no dots at all. Both
work because the starting point is `main.py`'s folder.

It follows that **you always run `main.py`**, never a file inside the folder.
If you try `python gui/session.py`, the starting point becomes the `gui`
folder, and you get `No module named 'storage'` even though nothing in the
code is wrong.

You will also meet imports that begin with a dot:

```python
from .session import Session     # "from the same folder as me"
from ..models import Booking     # "from the folder above me"
```

These are called relative imports. They only work in a file that is itself
being imported as part of a package. Run such a file directly and you get
`ImportError: attempted relative import with no known parent package`. We do
not use them in this course, but now you know what that message means.

One more: two files must not import each other. If `models.py` imports
`storage` and `storage.py` imports `models`, Python goes round in a circle and
reports `cannot import name ... from partially initialized module`. Decide
which file is the lower layer and let the imports point one way only. Here
`storage.py` imports `models.py` and never the other way round.

### Importing a module you had to install

Some modules come with Python: `os`, `random`, `math`, `sqlite3`. You import
them and they are there. Others, such as NiceGUI, must be installed first:

```
pip install nicegui
```

and only then will this work:

```python
from nicegui import ui
```

If you still see `No module named 'nicegui'` after installing it:

- **You may have more than one Python on your computer**, and `pip` installed
  the module into a different one from the one running your code. Install with
  the same command you run with:

  ```
  python -m pip install nicegui        Windows
  python main.py

  python3 -m pip install nicegui       Mac and Linux
  python3 main.py
  ```

  The `uba-tkinter` guide explains `pip`, `pip3`, `pip freeze` and virtual
  environments in full, in its section 1.

- Your editor may be using a different Python from your terminal. In VS Code,
  look at the Python version in the bottom right corner and click it to choose.
- The name you install is not always the name you import. You
  `pip install pillow` and then `import PIL`. Check the library's own page.
- You only install once per computer, not once per program.

### Type problems

Every value has a type: `"5"` is text (`str`), `5` is a whole number (`int`),
`5.0` is a decimal (`float`), and `None` is "nothing". Most beginner crashes
are a value that is not the type you thought it was.

| What you see | What it means |
|---|---|
| `TypeError: can only concatenate str (not "int") to str` | You joined text and a number with `+`. Use `str()`: `"TT$" + str(fare)`. |
| `ValueError: invalid literal for int() with base 10: 'abc'` | You gave `int()` something that is not a number. Check with `isdigit()` first, as `ask_number` does. |
| `AttributeError: 'NoneType' object has no attribute 'name'` | You have `None` where you expected an object. A `find_...` function found nothing and you did not check. |
| `TypeError: ... missing 1 required positional argument` | You made an object or called a function with too few values in the brackets. |
| `IndexError: list index out of range` | You asked for item 5 of a list with only 3 items. Often a line in a data file with too few fields. |

Three traps give no error at all, which makes them worse:

- **`input()` always gives text**, even when the user types a number. So does
  everything read from a file. `"10" < "9"` is `True`, because text is compared
  letter by letter, like words in a dictionary. Convert with `int()` before
  you compare or add. That is why `storage.py` wraps the fare in `int(...)`.
- **A function with no `return` gives back `None`.** If you `print` an answer
  inside a function instead of returning it, the caller receives `None`.
- **Leaving the brackets off a method does nothing.** `user.show` names the
  method. `user.show()` runs it.

### Type hints: what they do, and what they do not

You can write the type you expect next to each parameter. Here is
`read_lines` from `storage.py`, without hints and then with them:

```python
def read_lines(filename):

def read_lines(filename: str) -> list:
```

`filename: str` says "filename should be text". `-> list` says "this function
gives back a list". These are called type hints, and they improve the code in
three real ways:

- **The reader knows what to pass in** without reading the whole function.
  Does `find_booking` want a number or a `Booking`? With
  `def find_booking(booking_id: int)` nobody has to ask.
- **Your editor can warn you before you run anything.** Write
  `read_lines(42)` and VS Code underlines it.
- **Your editor can help you type.** Once it knows a variable is a `Booking`,
  it can offer `.status` and `.fare` as you type the dot.

Now the limits, which matter just as much:

- **Python itself ignores them.** They are notes for people and for tools.
  `read_lines(42)` still runs, and crashes somewhere inside the function with
  a less helpful message than the underline would have been.
- **They do not convert anything.** Writing `fare: int` does not turn `"120"`
  into `120`. You still need `int()`.
- **They say nothing about whether the value is sensible.** `filename: str`
  is satisfied by `"users.txt"`, by `"no-such-file.txt"` and by `""`. A
  `status: str` could be `"pending"` or `"banana"`. The `if` checks in
  `main.py` are still needed.
- **They cannot see what arrives while the program is running.** What the
  user types and what is in a file are only known at that moment. Hints check
  your code, not your data.

So a type hint is a promise you write down, not a guard on the door. Use them
to make your code easier to read and to let your editor catch slips early,
and keep writing the checks. The code in this folder has no hints, to keep the
first version plain. Adding them to `storage.py` is a good exercise.

### File paths: absolute, relative, and how to build them

A path is the address of a file. There are two kinds.

An **absolute path** is the full address, starting from the very top of the
disk. It means the same thing wherever you are:

```
C:\Users\gerard\Desktop\CTS-2026\uba-basic\data\users.txt    Windows
/Users/gerard/Desktop/CTS-2026/uba-basic/data/users.txt      Mac and Linux
```

A **relative path** is directions from where you are standing now:

```
data/users.txt         "the data folder here, then users.txt"
../uba-gui/main.py     ".." means "go up one folder first"
```

The trap is the phrase "where you are standing". For a relative path, that is
the folder your **terminal** is in when you run the program. It is *not* the
folder the code file is in. So this line:

```python
file = open("data/users.txt", "r")
```

works when you run `python main.py` from inside `uba-basic`, and gives
`FileNotFoundError` when you run `python uba-basic/main.py` from the folder
above, although not one character of the code changed. If you are ever
unsure where you are standing, ask:

```python
import os
print(os.getcwd())     # "current working directory"
```

Neither kind is the answer on its own:

| | Good | Bad |
|---|---|---|
| Absolute, typed into the code | Always points at the same place. | Only works on **your** computer. Nobody else has a folder called `C:\Users\gerard`. |
| Relative, typed into the code | Works on any computer. | Only works when run from the right folder. |

What we want is a path that starts from **the code file itself**. Python
gives every file a variable called `__file__` that holds that file's own
location, and `storage.py` builds on it:

```python
DATA_FOLDER = os.path.join(os.path.dirname(__file__), "data")
```

Read it from the inside out. `__file__` is where `storage.py` is.
`os.path.dirname(...)` is the folder it sits in. `os.path.join(..., "data")`
adds `data` on the end. The result is correct on every computer and from
every folder, which is why you will not find a path typed out anywhere in
this app.

**Building a path: joining strings, or using the path tools**

You could glue a path together yourself with `+`:

```python
path = DATA_FOLDER + "/" + filename
```

It often works, and it goes wrong in ways that are hard to see:

- Forget the `"/"` and you get `datausers.txt`. Put one on both halves and
  you get `data//users.txt`.
- Windows writes its paths with `\`, and inside a Python string `\` has a
  special meaning. `"data\new.txt"` is not what it looks like, because `\n`
  means "new line". If you must type a Windows path, put an `r` in front,
  `r"C:\data\new.txt"`, or simply use `/`, which Python accepts on Windows.

The path tools do the joining for you and put in the right separator for the
computer the code is running on. This is the one `storage.py` uses:

```python
import os
path = os.path.join(DATA_FOLDER, filename)
```

There is also a newer tool, `pathlib`, which you will see in other people's
code. It treats a path as an object and joins the pieces with `/`:

```python
from pathlib import Path

DATA_FOLDER = Path(__file__).parent / "data"
path = DATA_FOLDER / filename

path.exists()     # True or False: is the file there?
path.name         # "users.txt"
```

Both do the same job and both are part of Python, so there is nothing to
install. Pick one and stay with it. The rule that matters is the same for
both: **never type a full path into your code, and never build one with `+`.**

### A few more that catch everybody

- **You changed the code and nothing changed.** Did you save the file? Is the
  old copy of the app still running? Stop it and run it again.
- **`IndentationError`, or code that runs at the wrong time.** In Python the
  spaces at the start of a line are part of the meaning. Use four spaces for
  each level, and never mix tabs and spaces.
- **`=` and `==` are different.** `=` stores a value. `==` asks whether two
  values are equal. An `if` nearly always wants `==`.
- **`NameError: name 'bookigns' is not defined`.** Almost always a spelling
  mistake, or a variable used before the line that creates it.
- **`FileNotFoundError` for a file you can see.** You are almost certainly
  running from a different folder from the one the path expects. See the
  section on file paths above.
- **A `__pycache__` folder appeared.** Python makes it to start faster next
  time. Ignore it. It is safe to delete.
- **`SyntaxError` on a line that looks fine.** Look at the line *above*. A
  missing bracket or quote is usually reported one line late.

## 13. Where to find answers, and in what order

Section 12 covers the problems I already know you will meet. Sooner or later
you will hit one that is not on that list. What you do next is the most
valuable skill in this course, more than any one piece of Python.

Finding a fault is detective work. You have a crime scene (the error), some
witnesses (the values in your variables) and a reference library (the
documentation). Work through the steps below **in this order**, and only move
down a step when the one above has truly run out.

| Step | Where to look | What it gives you |
|---|---|---|
| 1 | The error message itself | What broke, and on which line |
| 2 | Your own code, with `print()` | What the values actually were |
| 3 | The official documentation | What the tool is supposed to do |
| 4 | Other people: a search, Stack Overflow, a classmate, me | Somebody who met this before |
| 5 | An AI assistant | A fast answer. The last resort, for the reasons below |

### A worked example, start to finish

I added one bad line, `hello`, to the end of `data/vehicles.txt` and ran the
app. It crashed before the first menu with this:

```
Traceback (most recent call last):
  File "main.py", line 22, in <module>
    vehicles = storage.load_vehicles()
               ^^^^^^^^^^^^^^^^^^^^^^^
  File "storage.py", line 91, in load_vehicles
    vehicles.append(Vehicle(parts[0], parts[1], parts[2], int(parts[3]), parts[4]))
                                      ~~~~~^^^
IndexError: list index out of range
```

Pretend you do not know the cause, and follow the steps.

**Step 1. Read the error.** Bottom line first: `IndexError: list index out of
range`. The lines above are the route, read downward: `main.py` line 22 called
`load_vehicles`, and inside it `storage.py` line 91 is where it broke. Python
has even underlined the exact piece with `^^^`: it is `parts[3]`. So the
question is now a small one. *Why does `parts` have no item 3?*

Notice what we have ruled out already. Nothing is wrong with `main.py`: it
only made the call. Nothing is wrong with the `Vehicle` class: we never got
that far. One line, one variable.

**Step 2. Question the witness.** We want to know what `parts` held at the
moment of the crash. Put a `print` on the line before the one that broke, and
run it again:

```python
parts = line.split("|")
print(parts)
```

```
['HDK 2210', 'Toyota', 'Axio', '4', 'kwame']
['HCZ 7734', 'Nissan', 'Tiida', '4', 'shiva']
['hello']
```

Two good lists of five, then a list of one, then the crash. `['hello']` has an
item 0 and nothing else, so `parts[3]` does not exist. We know *what*
happened. We do not yet know *why* `split` gave a list of one.

**Step 3. Look it up.** Two things in that line are worth looking up, and
both are in the official Python documentation.

The error, in the list of built-in exceptions:
<https://docs.python.org/3/library/exceptions.html#IndexError>

> Raised when a sequence subscript is out of range.

"Subscript" is the number in the square brackets. That matches what we saw.

The method, in the page on built-in types:
<https://docs.python.org/3/library/stdtypes.html#str.split>

> `str.split(sep=None, maxsplit=-1)`
> Return a list of the words in the string, using *sep* as the delimiter
> string.

So `split("|")` cuts the text at each `|`. The text `hello` has no `|` in it,
so there is nowhere to cut, and the whole thing comes back as one piece. That
is the *why*. The code is correct. The data is wrong.

**The fix.** Open `data/vehicles.txt`, delete the bad line, take your
`print` out again, and run the app.

Three steps, a few minutes, and you did not need anybody. You also now know
how `split` behaves for the rest of your life, which you would not if someone
had simply told you "delete the last line of the file".

### Step 3 in more detail: the official documentation

Always start with the people who made the tool. Their pages are correct, up
to date, and written for the version you are using.

**For Python itself**

| Page | Use it for |
|---|---|
| <https://docs.python.org/3/library/index.html> | The library reference. Every built-in function, type and module. Use the search box, or search the web for "python docs str.split". |
| <https://docs.python.org/3/library/exceptions.html> | Every error name, such as `IndexError` and `ValueError`, and what each one means. |
| <https://docs.python.org/3/tutorial/errors.html> | The tutorial chapter on errors. Python's own guide to reading a traceback. |
| <https://docs.python.org/3/faq/programming.html> | The Programming FAQ. Python's troubleshooting page: the questions that confuse everybody, answered by the people who wrote the language. |
| <https://docs.python.org/3/tutorial/index.html> | The tutorial, for when a whole topic is unclear and not only one function. |

The module this folder leans on most is `os.path`, which `storage.py` uses to
find the data folder. Its page is <https://docs.python.org/3/library/os.path.html>.
Open it and find `os.path.join` and `os.path.dirname`. Every module that comes
with Python has a page laid out the same way.

**For a module you installed**

Each one has its own site, and most have their own troubleshooting or FAQ
page. For NiceGUI, which the next two versions use:

| Page | Use it for |
|---|---|
| <https://nicegui.io/documentation> | The documentation. Every `ui.something`, each with an example you can run. |
| <https://github.com/zauberzeug/nicegui/wiki/FAQs> | The FAQ, which is its troubleshooting guide. Start here when the app behaves strangely but there is no error. |

For any other module, search for its name and the word "documentation", and
make sure the page you land on belongs to the project itself.

**How to read a documentation entry**

Do not read the whole page. Find the one entry you need and look for three
things:

1. **The signature**, the line that looks like `str.split(sep=None, maxsplit=-1)`.
   It lists what goes in the brackets. Anything with an `=` has a default and
   can be left out.
2. **What it returns.** Usually the first sentence. "Return a list of..."
   tells you the type you are getting back, and most type problems are solved
   right there.
3. **The example.** Copy it into a small file of its own, run it, then change
   it until it matches your case.

### Step 4: other people

If the error, your own `print`s and the documentation have not settled it,
somebody else has almost certainly met the same thing.

**Searching.** Copy the **last line** of the error into a search engine, with
the word `python` in front. Take out anything that only exists in your
program, such as your file names and variable names, because nobody else has
those:

```
python IndexError: list index out of range split
```

**Stack Overflow** is a question and answer site for programmers, and it is
where most of those searches will land you: <https://stackoverflow.com/questions/tagged/python>.
Read it with a careful eye:

- **Check the date.** An answer from 2012 may be for Python 2, where even
  `print` was written differently.
- **The accepted answer is not always the best one.** Read the top two or
  three and the comments under them.
- **Read the question as well.** Make sure their problem really is yours, and
  not only the same error name.
- **Do not paste in code you cannot explain.** Understand why it works, then
  write it yourself in your own program.

**Asking a question**, whether on a site, to a classmate or to me. The
quality of the answer depends on the quality of the question. Bring these
four things:

1. what you were trying to do
2. the **smallest piece of code** that still shows the problem
3. the **full error message**, copied as text, not a photo of your screen
4. what you have already tried

Stack Overflow explains this well in <https://stackoverflow.com/help/how-to-ask>
and <https://stackoverflow.com/help/minimal-reproducible-example>.

There is a pleasant surprise in item 2. Cutting your program down to the
smallest piece that still fails very often shows you the answer before you
have asked anyone.

### Step 5, and only step 5: an AI assistant

AI assistants are good at this, and that is exactly the problem. You are
not here to collect working programs. You are here to become somebody who
can make a broken program work. That skill is built in the minutes when you
are stuck: reading the error, forming a guess, testing it, being wrong and
guessing again. If you hand the error to an AI the moment it appears, you get
your answer and you skip the only part that was teaching you anything.

It is the same reason you do not learn to swim by being carried across the
pool. You arrive on the other side, and you still cannot swim.

There are practical reasons to leave it until last as well:

- **It can be wrong and sound certain.** It may describe a function that does
  not exist, or one from a different version. You can only catch that if you
  can already read the documentation, which is step 3.
- **It cannot see your computer.** It does not know which folder you ran
  from, what is in your data files or which Python you have. Those are the
  causes of most of the problems in section 12.
- **It will often fix the line and miss the lesson.** In the example above,
  an assistant might well rewrite `load_vehicles` to skip bad lines. The app
  would run, the bad line would still be in your file, and you would not know
  how `split` works.

When you have honestly worked through steps 1 to 4 and are still stuck, use it
properly:

- **Ask it to explain, not to fix.** "What does this error mean, and what
  should I check?" teaches you something. "Fix this" does not.
- **Tell it what you have already tried**, as you would a person.
- **Check what it says against the documentation.** Treat it as a classmate
  who is often right, not as the textbook.
- **Type the fix yourself**, and do not move on until you could explain every
  line of it to someone else. If you cannot explain it, you have not learned
  it. You have only borrowed it.

### The short version

Read the error. Print the values. Read the documentation. Search and ask.
Then, and only then, ask an AI. Each step you manage on your own is one you
will do faster next time.
