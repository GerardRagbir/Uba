# Lesson 10 - saving to a text file: create, read, update, delete

In lesson 9 the three users were typed into the code. Nobody could register,
and the app forgot everything when it closed. In this lesson the users move
into a text file, and the app learns to do the four things every app does
with its data.

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

Do these in order, with `data/users.txt` open in your editor beside the app:

1. Click **Create an account** and register yourself. Watch a new line
   appear at the end of the file.
2. You are logged in straight away. Change your name and click **Save
   name**. Watch your line change.
3. Change your password. Log out, and log in with the new one.
4. Click **Delete my account**. Watch your line disappear.

Each of those four steps is one letter of **CRUD**.

## What changed from lesson 9

| File | What happened |
|---|---|
| `data/users.txt` | **New.** One line for each user. |
| `models.py` | **New.** The `User` class. |
| `file_store.py` | **New.** The `FileStore` class, the only code that opens the file. |
| `pages/register_page.py` | **New.** Create. |
| `pages/account_page.py` | **New.** Update and delete. |
| `pages/login_page.py` | Asks the store for the user. Has a button to the register page. |
| `validation.py` | Five more checks, for registering. |
| `paths.py` | A `data` folder and `data_path()`. |
| `app.py` | Holds the store and the logged in user, and can change page. |
| `style.py`, `widgets.py`, `main.py`, `assets/` | Not changed. |

## 1. CRUD

Nearly everything an app does with stored data is one of four actions:

| Letter | Action | In this app | Store method | What happens to the file |
|---|---|---|---|---|
| **C** | Create | register | `add_user(user)` | a line is added at the end |
| **R** | Read | log in | `find_user(username)`, `read_users()` | nothing. It is only read. |
| **U** | Update | change name or password | `update_user(user)` | every line is written again, one of them changed |
| **D** | Delete | delete my account | `delete_user(username)` | every line is written again, bar one |

You will meet these four words in every database course and every job. Learn
to look at any feature and say which letters it uses. "Cancel a booking"
will be an Update, not a Delete. Think about why before lesson 12.

## 2. Three layers, three jobs

The app now has three kinds of file, and each kind knows nothing about the
kind above it.

```mermaid
flowchart TD
    P["pages/  -  the SCREEN<br/>reads boxes, shows messages"] --> S["file_store.py  -  the STORAGE<br/>reads and writes the file"]
    P --> M["models.py  -  the THINGS<br/>what a user is"]
    S --> M
    S --> F[("data/users.txt")]
```

| Layer | Knows about | Never touches |
|---|---|---|
| `pages/` | widgets, messages, the store's method names | the file, `open()`, the separator between fields |
| `file_store.py` | the file, lines of text, `User` | tkinter, labels, messages for the user |
| `models.py` | what a user is | tkinter, files |

Test it. Search `pages/` for the word `open`. It is not there. Search
`file_store.py` for `tkinter`. Not there either.

This is the most important design idea in the whole course, and here is
what it buys. In lesson 14 we throw `file_store.py` away and put a database
in its place. Because no page ever touched the file, **no page will need
rewriting**.

## 3. A model: the `User` class

```python
class User:
    def __init__(self, username: str, password: str, name: str):
        self.username = username
        self.password = password
        self.name = name
```

A **model** is a class that describes a thing in the real problem, not a
thing on the screen. `App` and `LoginPage` are about windows. `User` is
about the taxi business.

Before this lesson a user was a key and a value in a dictionary. Now it is
an object: three pieces of information that travel together, and a method,
`check_password`, that goes wherever they go. When a page holds a `User`, it
holds everything about that user.

## 4. How the store does each letter

Open `file_store.py` and read the methods in the order C, R, U, D.

**Reading** turns lines into objects. `"gerard|pax123|Gerard Ragbir"` is
split at each `|` into three pieces, and the pieces go into `User(...)`.

**Creating** opens the file in **append** mode and writes one line.

**Updating and deleting** cannot be done that way. A text file has no
"change line 3". So both methods do the same three things:

1. read every user into a list
2. change the list
3. write the whole list back

The three letters in `open(path, "r")` matter a great deal:

| Mode | Meaning | If the file exists | If it does not |
|---|---|---|---|
| `"r"` | read | reads it | **error** |
| `"a"` | append | adds to the end | makes it |
| `"w"` | write | **empties it first**, then writes | makes it |

`"w"` empties the file the moment it is opened. If the program stops
half-way through the writing, the data is gone. Keep that worry in mind. It
is one of the reasons databases exist.

**`with open(...) as file:`** opens the file, runs the indented lines, and
closes the file afterward, even if one of those lines fails. Use it every
time. A file left open may not be saved.

### What each method takes and gives back

| Method | Takes | Returns | Meaning of the return |
|---|---|---|---|
| `read_users()` | nothing | `list` of `User` | every user, possibly an empty list |
| `find_user(username)` | `str` | `User \| None` | the user, or `None` if there is no such user |
| `add_user(user)` | `User` | `bool` | `False` if the username was taken |
| `update_user(user)` | `User` | `bool` | `False` if there was no such user |
| `delete_user(username)` | `str` | `bool` | `False` if there was no such user |

The store never shows a message. It answers `True` or `False` and the page
decides what to say. That is the layer rule again: a store that popped up a
message box could not be used by the console app, or by a test.

## 5. The app remembers things for every page

```python
self.store = FileStore()     # where the data is
self.user = None             # who is logged in
```

Pages come and go. Each one is destroyed when the next is shown. Anything
that must outlive a page is kept in the app, and every page reaches it
through `self.app`:

```python
user = self.app.store.find_user(username)     # in the login page
self.app.log_in(user)

user = self.app.user                          # later, in the account page
```

There is one store and one "logged in user" in the whole program, because
there is one app.

## 6. Changing page, and a trap worth walking into

```python
def show_page(self, page_class) -> None:
    if self.page is not None:
        self.page.destroy()
    self.page = page_class(self.body, self)
    self.page.pack(fill="both", expand=True)
    self.update_idletasks()      # draw it now. A Mac needs to be told.
```

`show_page` is handed a **class**, without brackets: `show_page(RegisterPage)`.
A class is a value like any other. It can be passed to a method and called
there. `page_class(self.body, self)` is `RegisterPage(self.body, self)` when
`page_class` is `RegisterPage`. One method can now show any page that will
ever be written.

Now the trap. The login page has a button to the register page, and the
register page has a button back. The obvious code is for each to import the
other:

```python
# login_page.py                          # register_page.py
from pages.register_page import ...      from pages.login_page import ...
```

Try it. Add `from pages.login_page import LoginPage` to the top of
`register_page.py` and run the app:

```
ImportError: cannot import name 'LoginPage' from partially initialized
module 'pages.login_page' (most likely due to a circular import)
```

Follow what Python did. It began `login_page.py`, and on the import line it
left to run `register_page.py`. That file asked for `LoginPage`, which did
not exist yet, because `login_page.py` was still stuck on its import line.
Each file was waiting for the other. This is a **circular import**.

The cure is always the same: **make the imports point one way.** Here, the
register page does not import the login page. It asks the app:

```python
make_button(card, "Back to log in", self.app.show_login)
```

```mermaid
flowchart LR
    A["app.py"] --> L["login_page.py"] --> R["register_page.py"]
    A --> AC["account_page.py"]
    R -. "asks, does not import" .-> A
```

The same goes for what happens after a login. The login page does not import
`AccountPage`. It calls `self.app.log_in(user)` and the app decides where to
go. That will matter in the next lesson, when the answer starts to depend on
who logged in.

Take your extra import out again before you go on.

## 7. A rule that exists because of the file

Look in `validation.py`:

```python
if "|" in name:
    return "A name cannot have the | character in it."
```

There is nothing wrong with a `|` in a name. The rule is there because a
`|` would split the line in the wrong place when the file is read back. The
way we store the data has leaked into what the user is allowed to type. Note
it. It goes away in lesson 14.

## Exercises

1. Do the three TRYs at the bottom of `file_store.py`.
2. Add a count to the login page: "4 accounts registered". Which store
   method do you need, and which letter of CRUD is it?
3. The account page lets you change your name and your password. Why does it
   not let you change your username? What else would have to change?
4. `update_user` and `delete_user` both read every line and write every line.
   Add `print` lines to see how often the file is read during one login and
   one name change.
5. Write a method `count_users()` on the store. Then write it a second way.
   Which is better, and why?

## What is wrong with this version

- **Passwords are in plain text.** Open the file and read them. The
  database version in `uba-advanced` shows how they should be stored.
- **Every update rewrites the whole file**, and a crash at the wrong moment
  empties it.
- **Two copies of the app will overwrite each other.** Each reads the file,
  changes its own list, and writes it back.
- **Everybody is the same kind of user.** Gerard is a customer, Kwame is a
  driver, and the admin is the admin, and all three get the same page.

The first three wait for the database. The last one is next.

Next: [lesson11_menus_roles](../lesson11_menus_roles/).
