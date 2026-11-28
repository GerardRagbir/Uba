# Lesson 9 - forms and validation: the login form

At the end of lesson 8, typing `two` into the passengers box produced an
error in the terminal and nothing in the window. From the user's chair the
button was broken.

This lesson builds the first real form of the taxi app, the login, and makes
it impossible to break by typing the wrong thing. Checking what a user typed
before you use it is called **validation**.

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

| Username | Password |
|---|---|
| `gerard` | `pax123` |
| `kwame` | `drive123` |
| `admin` | `admin123` |

Log in properly once. Then spend a few minutes trying to break it: empty
boxes, spaces, capitals, wrong passwords, pressing Enter where you would
normally click. Nothing reaches the terminal.

## What changed from lesson 8

| File | What happened |
|---|---|
| `validation.py` | **New.** The checks, as plain functions. |
| `widgets.py` | **New.** The `make_...` methods from `App`, now plain functions. |
| `pages/login_page.py` | **New.** The login form, as a class of its own. |
| `pages/__init__.py` | **New.** An empty file that makes `pages` importable. |
| `app.py` | Smaller. It builds the header and the status line and puts a page between them. The fare form is gone, and comes back as a real booking in lesson 12. |
| `paths.py`, `style.py`, `main.py`, `assets/` | Not changed. |

## 1. A page is a class

```python
class LoginPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=Style.BACKGROUND)
        self.app = app
```

You have seen this shape. `class App(tk.Tk)` said "an App is a window".
This says "a LoginPage **is a frame**, with a login form built into it". The
App makes one and packs it into the body:

```python
self.page = LoginPage(self.body, self)
self.page.pack(fill="both", expand=True)
```

The two arguments are worth a moment:

| Parameter | Type | What is passed | Why |
|---|---|---|---|
| `parent` | a widget | `self.body` | where the page sits on the screen |
| `app` | `App` | `self`, the App | so the page can call the app's methods: `self.app.set_status(...)` |

The page keeps the app as `self.app`. That one line is how every page in
this course talks to the rest of the program. Read `self.app.set_status("...")`
as "this page asks its app to change the status line".

Every page from here on is a class built this way, in a file of its own.

## 2. A folder of code: the `pages` package

```
lesson09_login_form/
    main.py
    app.py
    style.py   paths.py   validation.py   widgets.py
    pages/
        __init__.py
        login_page.py
    assets/
        logo.png
```

A folder that holds Python files to be imported is called a **package**. The
dot in an import is the path into it:

```python
from pages.login_page import LoginPage
#    folder.file             class
```

`__init__.py` marks the folder as a package. Ours is empty and that is
normal.

**The surprise.** `login_page.py` is inside `pages`, and it says
`from style import Style`. But `style.py` is not in `pages`. It is one folder
up. Why does that work?

Go back to lesson 5, idea 3: Python looks first in the folder of the file
you **ran**. You ran `main.py`. So every import in every file of the app is
looked up from `main.py`'s folder, wherever the importing file lives.

That has a consequence, and the second TRY in `login_page.py` shows it: run
`login_page.py` directly and Python looks in `pages/`, finds no `style.py`
there, and stops. **Always run `main.py`.** A page is not a program.

## 3. A function that never uses `self`

In lesson 8, `make_label` was a method of `App`. Read it again: it never
touched `self`. It only used its parameters.

A method that does not use `self` does not need to be a method. So
`make_label`, `make_entry`, `make_button` and a new `make_card` moved to
`widgets.py` as plain functions. Any page imports them and calls them
without `self.` in front.

Ask this of every method you write: *does it need to know which object it
belongs to?* If not, it is a function.

## 4. Validation

### What to check

There are two kinds of check, and they answer different questions.

| Kind | The question | Example | Where it lives |
|---|---|---|---|
| **Format** | Could this possibly be right? | "A username has no spaces in it." | `validation.py` |
| **Truth** | Is it right, given what we know? | "Wrong username or password." | where the data is: `login_clicked`, for now |

Format checks come first because they are cheap and need nothing but the
text. There is no reason to go looking for a user called nothing-at-all.

### How a check reports back

Every function in `validation.py` has the same shape:

```python
def check_username(username: str) -> str:
    if username == "":
        return "Please type your username."
    if " " in username:
        return "A username has no spaces in it."
    return ""
```

It returns `""` when the text is fine, and a message when it is not. The
form then needs only one pattern, over and over:

```python
problem = validation.check_username(username)
if problem != "":
    self.show_problem(problem, self.username_box)
    return
```

This is the "check, and `return` early" from the four steps in `uba-basic`.
Each failed check ends the method, so every line below can trust that
everything above passed.

`validation.py` does not import tkinter. Its functions take text and give
text. Do the TRY at the bottom of that file: you can test them from a Python
prompt with no window at all. A check that is tangled up with labels and
boxes can only be tested by clicking.

### Other ways to think about it

The `""`-or-a-message design is one choice of several. You will meet all of
these:

| Design | Looks like | Good | Not so good |
|---|---|---|---|
| Return a message (ours) | `-> str`, `""` means fine | one value carries both the answer and the reason | `""` meaning "good" must be learned |
| Return a bool | `-> bool` | reads naturally: `if is_valid(x):` | the form must make up the message, and cannot tell *which* rule failed |
| Raise an error | `raise ValueError("...")` | cannot be ignored by accident | needs `try` and `except`, which we have not covered |
| Check as they type | tkinter's `validatecommand` | the user cannot even type a bad character | fiddly to set up, and annoying when overdone |

There is also a choice of **when**: on every key, when the user leaves a
box, or when they click the button. We check on the button. It is the
simplest, and it never nags somebody who has not finished typing.

### How to tell the user

Compare this form with the pop-up `messagebox` in `uba-tkinter`:

- **The message is in the form**, in red, next to where the problem is. No
  pop-up to dismiss.
- **One problem at a time**, the most basic first.
- **It says what to do**, not what went wrong inside the program. "Please
  type your username", not "username is empty".
- **The cursor moves to the box that needs fixing** (`box.focus()`).
- **It never blames.** "A username has no spaces in it", not "Invalid
  username!".

### Tidy before you judge

```python
username = self.username_box.get().strip().lower()
password = self.password_box.get()
```

`"Gerard "` with a capital and a stray space is plainly meant to be
`gerard`. So the username is tidied first. The password is left alone,
because a space or a capital in a password is part of the password.

### Two small security habits

- **One message for two failures.** A wrong username and a wrong password
  both say "Wrong username or password". Saying which it was would tell a
  stranger which usernames exist.
- **The password box is emptied after a failure**, and shows stars while
  typing (`show="*"`).

## 5. Keys as well as clicks: `bind`

```python
self.password_box.bind("<Return>", self.enter_pressed)

def enter_pressed(self, event) -> None:
    self.login_clicked()
```

`bind` connects something that happens to a widget with a method. The first
argument names what happens, and `"<Return>"` is the Enter key.

| | Given by | The method receives |
|---|---|---|
| `command=self.login_clicked` | a button | nothing |
| `.bind("<Return>", self.enter_pressed)` | any widget | one argument, the **event** |

That is why there are two methods. `enter_pressed` exists only to accept the
event and pass the job on.

Some other events to try: `"<Escape>"`, `"<Button-1>"` (a left click),
`"<FocusOut>"` (the user left the box), `"<Key>"` (any key).

## The shape of every form

`login_clicked` has four numbered parts. Every form in the rest of the
course is the same four:

1. **read** the boxes, and tidy them
2. **check** the format, one box at a time, stopping at the first problem
3. **check** against what the app knows
4. **act**, and tell the user it worked

## Exercises

1. Do the TRYs in `login_page.py` and `validation.py`.
2. Add a rule to `check_username`: no more than 15 characters. Where in the
   function should it go?
3. Count failed logins in `self.attempts`. After three, change the message
   to "Too many tries" and switch the button off. You will need to keep the
   button in `self` and use `.config(state="disabled")`.
4. Make the Escape key empty both boxes.

## What is wrong with this version

- **The users are typed into the code.** Nobody can register, and changing a
  password means editing a Python file.
- **Logging in leads nowhere.** The form says welcome and stays where it is.

The next lesson fixes the first, and starts on the second.

Next: [lesson10_file_crud](../lesson10_file_crud/).
