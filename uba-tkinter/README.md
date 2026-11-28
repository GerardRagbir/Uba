# UBA Taxi Booking - tkinter version

A note from your lecturer. Read this first, then follow the trail through the code.

In `uba-basic` we built a taxi booking app that runs in the terminal. In this
folder we take that same app and give it windows, buttons and text boxes,
using **tkinter**, the GUI toolkit that comes with Python.

This folder is a **step by step guide**. You do not jump from the console app
to a finished GUI. You get there in five small files, each one adding a single
idea to the one before, and each one a program you can run.

The point of the exercise is to see how little has to change. `models.py` and
`storage.py` are not touched. The checks, the lists and the saving are the
lines you already wrote. Only the asking and the showing are new.

`uba-gui` does this same job with a library called NiceGUI, which draws the
app in a browser and is built from classes. This version stays closer to what
you know: nothing to install, and plain functions throughout. Do this one
first if classes still feel new.

## 1. Set up and run

Most of you are on Windows, so every command in this guide is shown for
Windows first and for Mac and Linux second. Nearly always the only difference
is the first word: `python` on Windows, `python3` on Mac and Linux.

tkinter comes with Python, so there is normally nothing to install. Check that
yours is working:

```
python -m tkinter         Windows
python3 -m tkinter        Mac and Linux
```

A small test window should open. Close it. If it did, your tkinter is working.
Read the next few short parts anyway. They explain what you just checked.

### The dependency: what it is and how to get it

A **dependency** is code somebody else wrote that your program needs before
it can run. This app has exactly one, tkinter. Dependencies come in two kinds,
and you get each kind in a different way.

| Kind | Examples | How you get it |
|---|---|---|
| Comes with Python (the "standard library") | `os`, `random`, `sqlite3`, **`tkinter`** | Already there. Only `import` it. |
| Made by other people, kept on the internet | `nicegui`, `requests`, `pillow` | Install it once with `pip`, then `import` it. |

tkinter is the first kind. That leads to the mistake nearly everybody makes
once:

```
pip install tkinter
ERROR: No matching distribution found for tkinter
```

There is no such thing to download. tkinter is not on the site that `pip`
installs from, because it is meant to arrive with Python itself.

On some computers Python was installed with that part left out. If the test
window above did not open and you saw `No module named 'tkinter'` or
`'_tkinter'`, add it the way your system does it. This is **not** a `pip`
command:

| Your computer | What to do |
|---|---|
| Windows | Run the Python installer again, choose Modify, and tick "tcl/tk and IDLE". |
| Mac, Python from python.org | It is included. Reinstall Python if it is missing. |
| Mac, Python from Homebrew | `brew install python-tk` |
| Linux (Ubuntu or Debian) | `sudo apt install python3-tk` |

Then run the test command again to check.

### `requirements.txt`

Most Python projects have a file called `requirements.txt`. It is a plain
list of the second kind of dependency, the ones that must be installed, with
one name on each line. Whoever downloads the project installs the whole list
with a single command:

```
python -m pip install -r requirements.txt       Windows
python3 -m pip install -r requirements.txt      Mac and Linux
```

`-r` means "read the names from this file". Make it a habit: when you open a
project for the first time, look for this file and run that command before
anything else.

This folder has a `requirements.txt`. Open it. It has comments and **no
names**, because the only dependency is tkinter and tkinter cannot be
installed with `pip`. Run the command anyway. It finishes straight away and
installs nothing, which is the correct result for this app.

Compare that with `uba-gui`, which needs NiceGUI. Its list would have one
line, `nicegui`, and the same command would download it.

So the rule for what goes in the file is simple. **If you had to `pip install`
it, it goes in `requirements.txt`. If it came with Python, it does not.**

### `pip`: install, `pip3`, and freeze

`pip` is the program that downloads libraries and installs them. It comes
with Python. You type it in the terminal, not inside a Python file.

| Command | What it does |
|---|---|
| `pip install nicegui` | Downloads one library and installs it. |
| `pip install -r requirements.txt` | Installs every library named in the file. |
| `pip install --upgrade nicegui` | Replaces a library with its newest version. |
| `pip uninstall nicegui` | Removes it. |
| `pip list` | Shows what is installed, as a table for you to read. |
| `pip freeze` | Shows what is installed, in the layout `requirements.txt` uses. |
| `pip --version` | Shows which Python this `pip` belongs to, and where it lives. |

**`pip`, `pip3` and `python -m pip`.** You will see all three in tutorials.
They do the same job. The difference is *which Python* they install into,
and that matters as soon as a computer has more than one.

| You type | What you get |
|---|---|
| `pip` | Whichever `pip` your computer finds first. On Windows that is normally the right one. On Mac and Linux it may be missing, or belong to an old Python 2. |
| `pip3` | The `pip` for Python 3. On Windows it is normally the same program as `pip`. On Mac and Linux it is the usual one to type. |
| `python -m pip` | The `pip` belonging to **exactly the Python you named**. The safest, and the one this guide uses. |

So install with the same word you run with:

```
python -m pip install -r requirements.txt       Windows
python3 -m pip install -r requirements.txt      Mac and Linux
```

If `python main.py` runs your program, then `python -m pip install ...` puts
the library where that program will find it. On Windows, `py` works in place
of `python` in both.

When a library "is installed" and Python still says `No module named ...`,
ask `pip` where it has been putting things:

```
pip --version
pip 24.0 from C:\Users\you\AppData\Local\Programs\Python\Python312\Lib\site-packages\pip (python 3.12)
```

The path and the Python version at the end tell you which Python that `pip`
serves. If it is not the one running your code, you have found the problem.

**`pip freeze`.** This prints every library you have installed, each with its
exact version, one on each line:

```
pip freeze
nicegui==2.5.0
```

The `==` pins the version: "this one exactly". That is the layout of a
`requirements.txt`, so the file can be written straight from it. The `>`
means "put the output in this file instead of on the screen":

```
pip freeze > requirements.txt
```

`pip install -r` reads the list. `pip freeze >` writes it. Three things to
know before you use it:

- **It lists everything in that Python**, including libraries from other
  projects, and the libraries that your libraries needed. Use it inside a
  virtual environment (next part) and the list is only this project's.
- **`>` replaces the file without asking.** In this folder `pip freeze`
  prints nothing, because nothing was installed. Running
  `pip freeze > requirements.txt` here would swap our file, comments and all,
  for an empty one.
- **tkinter never appears in it**, for the reason you already know. `pip`
  did not install it, so `pip` does not list it.

### Virtual environments, and the folder to check

A **virtual environment**, or **venv**, is a private copy of Python for one
project. It is a folder, nearly always called `.venv` (sometimes `venv` or
`env`), sitting inside the project folder. Libraries installed while it is
switched on go into that folder and nowhere else, so two projects can need
different versions of the same library and not fight over it.

This app does not need one, because it installs nothing. You will meet them
from `uba-gui` onward and in almost every project you download, so learn to
recognise one now.

**Does this project have one?** Look for a `.venv` folder in the project. A
venv is never shared with the code (this repo's `.gitignore` leaves it out),
so a project you download will not have one until you make it:

```
python -m venv .venv         Windows
python3 -m venv .venv        Mac and Linux
```

**If one exists, look inside it.** This is the first thing to check when
imports misbehave. The folder to open has a different name on each system:

| | Windows | Mac and Linux |
|---|---|---|
| The folder to check | `.venv\Scripts\` | `.venv/bin/` |
| Its Python | `python.exe` | `python`, `python3` |
| Its pip | `pip.exe`, `pip3.exe` | `pip`, `pip3` |
| The switch | `activate.bat`, `Activate.ps1` | `activate` |
| Where installed libraries go | `.venv\Lib\site-packages\` | `.venv/lib/python3.x/site-packages/` |

```
dir .venv\Scripts            Windows
ls .venv/bin                 Mac and Linux
```

That folder holds the venv's **own** `python` and its **own** `pip`. They
are not the ones the rest of your computer uses. A venv only helps if those
are the two you are running.

**Switching it on.** This is called activating:

```
.venv\Scripts\activate               Windows, Command Prompt
.venv\Scripts\Activate.ps1           Windows, PowerShell
source .venv/bin/activate            Mac and Linux
```

Your prompt now starts with `(.venv)`. From here until you close the terminal
or type `deactivate`, the words `python` and `pip` mean the ones in that
folder. If PowerShell refuses with "running scripts is disabled on this
system", use Command Prompt, or run this once and try again:

```
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**Checking which one you are really using.** Ask the computer where it is
finding `python`:

```
where.exe python             Windows (the first line is the one in use)
which python3                Mac and Linux
```

With the venv on, the answer should be inside `.venv\Scripts` or `.venv/bin`.
If it is somewhere else, the venv is not on.

You can also skip activating and name the venv's Python directly:

```
.venv\Scripts\python main.py         Windows
.venv/bin/python main.py             Mac and Linux
```

**The classic trap.** You install a library with the venv off and run the
program with it on, or the other way round. The library is on your computer,
in a different Python from the one running the code, and you get
`No module named ...`. The fix is never to install it "again and harder". It
is to look in the folder above, see which `python` and `pip` you are using,
and make them match.

VS Code has the same choice to make. Click the Python version in the bottom
right corner and pick the one whose path goes through `.venv`.

### Importing it

Installing puts the code on your computer. **Importing** brings it into one
particular file so that the file can use it. Every file that uses tkinter
starts with these lines:

```python
import tkinter as tk
from tkinter import ttk, messagebox
```

- `import tkinter as tk` brings in the main toolkit and gives it the short
  name `tk`, so that we write `tk.Label` and not `tkinter.Label`.
- `ttk` and `messagebox` are two smaller parts that live inside tkinter.
  They are not brought in by the first line, so they are asked for by name.
  `ttk` gives us the dropdown, and `messagebox` gives us the pop-up messages.

`step1_window.py` only needs the first line. `step2_login.py` adds
`messagebox`, and `step4_lists.py` adds `ttk`. A file imports what it uses
and nothing more.

The other two imports in `main.py` are the ones you already know. `storage`
and `models` are our own files, sitting in the same folder, so they need no
installing either.

### Run the app

From inside the `uba-tkinter` folder, run the finished app:

```
python main.py            Windows
python3 main.py           Mac and Linux
```

A window opens. The app runs until you close the window or click Exit.

Logins to try:

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Driver | `kwame` | `drive123` |
| Driver | `shiva` | `drive123` |
| Passenger | `gerard` | `pax123` |

Use it as all three kinds of user before you read any code, the same as you
did with the console app. Book a ride as `gerard`, accept and complete it as
`kwame`, and look at all the bookings as `admin`.

## 2. What changed from the console version

| File | What happened to it |
|---|---|
| `models.py` | **Not changed.** Same `User`, `Pax`, `Driver`, `Admin`, `Vehicle`, `Destination`, `Booking`. |
| `storage.py` | **Not changed.** Same text files, same `load_...` and `save_all` functions. |
| `data/` | **Not changed.** The same four text files. |
| `main.py` | **Rewritten, function by function.** Same order, same headings, same checks. Each menu became a page of buttons. |
| `step1_window.py` to `step4_lists.py` | **New.** The four stages on the way to `main.py`. |
| `requirements.txt` | **New.** The list of libraries to install. Empty for this app, and section 1 explains why. |

## 3. The whole guide in one table

Everything in this folder is one of these swaps. Keep this table open.

| In the console app | In the tkinter app |
|---|---|
| `print("some text")` | a `Label` in the window, or a pop-up `messagebox` |
| `answer = input("Question: ")` | a `Label` for the question and an `Entry` box for the answer, read later with `.get()` |
| a numbered menu, and `if choice == "1":` | one `Button` for each option |
| printing a list, one line at a time | a `Listbox` with one row for each line |
| typing the number of a booking | clicking its row in the `Listbox` |
| typing the number of a destination | choosing it from a dropdown, a `Combobox` |
| `while True:` to show the menu again | `window.mainloop()`, which waits for the next click |
| `return` to leave a menu | a button that draws another page |
| the `if` checks, the lists, `storage.save_all(...)` | **exactly the same** |

The last row is the important one. Read it twice.

## 4. The trail - read the files in this order

Each file starts with a `STOP` comment that tells you where you came from and
where to go next. Inside the files, look for comments that start with `NOTICE`
(something worth understanding) and `TRY` (something to change and re-run).

Run each file before you read it, and keep `uba-basic/main.py` open beside it.

| Stop | File | What it adds | Size |
|---|---|---|---|
| 1 | `step1_window.py` | A window, a label and a button. No taxi app yet. | tiny |
| 2 | `step2_login.py` | The console `login()` moved into a window. | small |
| 3 | `step3_pages.py` | More than one screen. **Spend the most time here.** | small |
| 4 | `step4_lists.py` | Lists, dropdowns and saving. The whole passenger side. | medium |
| 5 | `main.py` | Register, driver and admin. Nothing new, only more of it. | the full app |

## 5. The guide, step by step

### Step 1 - a window, a label, a button

Every tkinter program has the same skeleton:

```python
import tkinter as tk

window = tk.Tk()                                   # make the window
tk.Label(window, text="Hello").pack()              # put things in it
tk.Button(window, text="Click me", command=say_welcome).pack()
window.mainloop()                                  # show it, and wait
```

The things you put in a window (labels, buttons, boxes) are called
**widgets**. Run `step1_window.py` and do its three `TRY`s before going on.
They show you the three mistakes everybody makes in their first week.

### Step 2 - turn `input()` and `print()` into widgets

Here is the heart of the whole exercise. The console `login()` on the left,
the tkinter one on the right:

```python
# console                                   # tkinter
username = ask("Username: ")                username = username_box.get().strip()
password = ask("Password: ")                password = password_box.get().strip()
user = find_user(username)                  user = find_user(username)
if user is not None and \                   if user is not None and \
        user.check_password(password):              user.check_password(password):
    print("Welcome, " + user.name)              messagebox.showinfo("UBA", "Welcome, " + user.name)
```

The two lines in the middle did not change at all. `find_user` was copied
across without touching it, and `check_password` is still in `models.py`.

There is one real difference, and it is about **time**. The console asks a
question and waits right there for the answer. A window cannot. It draws all
its boxes first, and reads them later, when a button is clicked. So the code
is in two parts: draw the boxes at the top of the file, then write the
function that reads them.

### Step 3 - more than one screen

The console moved between menus by calling functions: `run()` called
`pax_menu(user)`, and a `return` came back. We keep that idea. There is only
ever one window, and a **page** is a function that wipes the window and draws
itself:

```python
def menu_page(user):
    clear()                                  # wipe the window
    heading(user.role.upper() + " menu")     # draw this page
    label("Welcome, " + user.name + "!")
    button("Log out", start_page)            # a button that draws another page
```

Going to another page means calling its function. That is all.

This step also gathers the three-line widget code from step 2 into small
helper functions: `heading`, `label`, `ask_box`, `button`, `message`. They
are the tkinter cousins of the console's `ask` and `ask_number`, and they are
why the later pages are so short.

### Step 4 - lists, choosing and saving

The console printed a list and asked you to type a number. A window shows the
list in a `Listbox` and lets you click a row. The loop is the same loop. It
collects the text where it used to print it:

```python
# console                                   # tkinter
for booking in bookings:                    for booking in bookings:
    if booking.pax_username == ...:             if booking.pax_username == ...:
        booking.show()                              mine.append(booking)
                                                    lines.append(booking_text(booking))
                                            box = list_box(lines)
```

Then look at `book()` inside `book_ride_page`. The four lines that create the
booking, add it to the list and save it are the same four lines as the console
`book_ride`. After saving, the page is drawn again so that it shows the change.

### Step 5 - the rest of the app

`main.py` adds the register page, three driver pages and four admin pages.
Not one of them uses anything that steps 1 to 4 did not. If you understood
`my_bookings_page`, you can already read `pending_page` and `trips_page`. If
you understood `book_ride_page`, you can read every "add" form on the admin
side.

## 6. Five tkinter ideas you need

**1. Make it, then pack it.**
`tk.Label(window, text="Hello")` makes a label. `.pack()` puts it in the
window, underneath whatever was packed before. The order of your code is the
order on the screen, top to bottom. A widget that is never packed is never
seen.

**2. A button is given a function to call, without brackets.**

```python
tk.Button(window, text="Log in", command=login)
```

`login` with no brackets means "call this later, when clicked".
`login()` with brackets would call it straight away, which is wrong here.

**3. `lambda:` is for when the function needs something in its brackets.**

```python
button("Log out", start_page)                        # nothing needed: no brackets
button("Book a ride", lambda: book_ride_page(pax))   # needs pax: use lambda
```

Read `lambda:` as "when clicked, do this". It wraps the call up so that it
runs later and not now.

**4. We keep a box in a variable so we can read it later.**

```python
username_box = ask_box("Username")     # when drawing the page
...
read(username_box)                     # later, in the button's function
```

**5. A function inside a function can see the boxes above it.**

```python
def start_page():
    username_box = ask_box("Username")       # belongs to start_page

    def login():                             # written inside start_page...
        user = find_user(read(username_box)) # ...so it can see username_box

    button("Log in", login)
```

Every page is built in that shape: draw the boxes, write the function that
reads them, then make the button that calls it.

## 7. The one big idea: draw the page again

After anything changes, the app does not try to fix up one row of a list. It
calls the page's function again, which wipes the window and draws the whole
page from the lists. That is the GUI version of the console app printing the
menu again after every choice.

So the four steps from `uba-basic` (ask, check, change, save) become five:

1. **read** the boxes
2. **check** them with `if`, and stop with a message if something is wrong
3. **change** the list
4. **save** it to the file
5. **draw the page again**, then tell the user with `message(...)`

Steps 2, 3 and 4 are the console code. Only 1 and 5 are new.

## 8. Recipes

**Add a button that does something to a page**

1. Inside the page's function, write `def my_action():` using the five steps.
2. Under it, add `button("My button", my_action)`.

**Add a box to a form**

1. Draw it: `email_box = ask_box("Email")`.
2. Read it inside the button's function: `read(email_box)`.

**Add a whole new page**

1. Write `def my_page(user):`. Start it with `clear()` and a `heading(...)`.
2. End it with `button("Back", lambda: open_menu(user))`.
3. Add a button for it on a menu: `button("My page", lambda: my_page(user))`.

## 9. Exercises

Start at the top. Each one is a little harder than the one before.

1. Change the title of the window and the size it opens at.
2. Add a "Help" page with two labels and a Back button, and open it from the
   passenger menu.
3. On the driver's My trips page, show only the trips that are completed.
4. On the driver menu, add a label showing the total of the fares from the
   driver's completed trips.
5. On the register page, refuse a password shorter than six characters.
6. On the Users page, show each passenger's phone number and each driver's
   permit number. You will need an `if` on `user.role`. Why did the console
   version not need one?
7. Let a driver release a booking they accepted, so that it goes back to
   pending.
8. Add an admin action to remove the selected destination.
9. Add a `text()` method to each class in `models.py` that **returns** the
   text where `show()` prints it. Then delete the four `..._text` functions
   from `main.py` and use the methods. Does exercise 6 still need its `if`?

## 10. Things this version does not do well

Be ready to discuss these.

- **`show()` could not be reused.** The classes print themselves, and a
  `print` goes to the terminal, not into a window. So `main.py` builds the
  same text a second time, and lost the "each kind of user shows itself" trick
  along the way. What does this tell you about `print` and `return` inside a
  class? Exercise 9 is the fix.
- **The rules are written twice.** The check that only a pending booking can
  be cancelled is now in `uba-basic/main.py` and again in this `main.py`. If
  the rule changes, both must be changed. Where could that check live so that
  both versions share one copy?
- **Every widget is stacked top to bottom** with `pack()`. It is simple and it
  is not pretty. tkinter can also place widgets in rows and columns with
  `grid()`. We did not, to keep the code short.
- **A long list runs off the bottom of its box.** There is no scroll bar. You
  can still scroll it with the mouse wheel, but nothing tells the user so.
- **Everything from the console version is still true.** Passwords are in
  plain text, booking numbers come from the length of the list, the whole
  file is rewritten on every save, and two copies of the app running at once
  will overwrite each other.

## 11. When things go wrong

The general advice is in `uba-basic/README.md`: section 12 covers imports,
types and paths, and section 13 is how to trace an error and where to look
for answers. All of it applies here. These are the ones particular to tkinter.

| What you see | What it means |
|---|---|
| The window opens and something is missing | You made the widget and did not `.pack()` it. |
| A button does its job as soon as the page opens, then never again | You wrote `command=login()` with brackets. Take them off, or use `lambda:`. |
| The program ends at once and no window appears | `window.mainloop()` is missing. It must be the last line. |
| A new page appears underneath the old one | The page function does not start with `clear()`. |
| `No module named 'tkinter'` or `'_tkinter'` | Your Python was installed without it. See the table in section 1. |
| `pip install tkinter` fails with `No matching distribution found` | tkinter is not installed with `pip`. See section 1. |
| A library is installed and Python still says `No module named ...` | It went into a different Python. See "Virtual environments, and the folder to check" in section 1. |
| `module 'tkinter' has no attribute 'Tk'` | You have a file of your own called `tkinter.py`. Python is importing yours. Rename it. |
| `NameError: name 'login' is not defined` | The button was made above the function it calls. Define the function first. |
| A number from a box will not add up or compare | `.get()` always gives text, the same as `input()`. Use `read_number`. |
| A list button acts on the last row when no row was clicked, or gives `IndexError` on an empty list | `chosen(box)` gave `-1` and it was not checked. In Python, item `-1` of a list is the last one. |
| The window freezes and says "not responding" | Your function is taking a long time, or is stuck in a loop. Nothing can be clicked until the function ends. |
| An error appears in the terminal and the window stays open | tkinter reports the error and carries on. **Keep the terminal in view** while you work. That is where the traceback is. |

Where to look things up, in the order from section 13 of the `uba-basic` guide:

| Page | Use it for |
|---|---|
| <https://docs.python.org/3/library/tkinter.html> | The official tkinter page. Start here. |
| <https://docs.python.org/3/library/tkinter.ttk.html> | The `ttk` widgets, including `Combobox`. |
| <https://docs.python.org/3/library/tkinter.messagebox.html> | The pop-up messages. |
| <https://tkdocs.com/tutorial/> | A full tutorial, with a page for each widget. Not official, but widely used. |

## 12. Where this goes next

`uba-gui` builds the same screens with NiceGUI. When you read it, you will
meet the ideas from this folder again under different names: a page that
draws itself, a button given a method without brackets, a box kept in a
variable, and redrawing after every change. There the pages are classes, and
the function-inside-a-function trick is replaced by `self`.
