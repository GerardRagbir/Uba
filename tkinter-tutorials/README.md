# UBA Taxi Booking - the tkinter tutorials

A note from your lecturer. Read this first, then start at lesson 1.

`uba-tkinter` showed you a finished console app turned into a window in
five steps, with plain functions. This folder starts further back and goes
much further forward. It begins with an empty window of seven lines and
ends with a taxi booking app that has a login, three kinds of user, a
database that cannot be double-booked, and a map.

It gets there in **eighteen lessons**. Each lesson is a folder. Each folder
is a complete program that runs, and each one is the folder before it with
**one new idea** added. Nothing appears without a reason: every lesson ends
by pointing out what is wrong with what we have, and the next lesson fixes
it.

So this is a story, and it should be read in order. If you skip to lesson
14 you will see a database class and not know why it has the methods it
has. If you arrive at lesson 14 from lesson 12, you will have asked for it.

## 1. Set up and run

You need Python 3.10 or newer. For the first seventeen lessons there is
nothing to install: tkinter and sqlite3 both come with Python.

Most of you are on Windows, so every command is shown for Windows first and
for Mac and Linux second. Nearly always the only difference is the first
word.

Check that your tkinter works:

```
python -m tkinter         Windows
python3 -m tkinter        Mac and Linux
```

A small test window should open. If it does not, section 1 of
`uba-tkinter/README.md` tells you how to add tkinter to your Python, and
explains `pip`, `requirements.txt` and virtual environments. You will need
those for lesson 18 and not before.

**To run any lesson**, go into its folder and run `main.py`:

```
cd lesson01_scaffold          Windows
python main.py

cd lesson01_scaffold          Mac and Linux
python3 main.py
```

Always run `main.py`, and always from inside the lesson's own folder.
Lesson 5 and lesson 7 explain why both of those matter.

From lesson 9 on there is a login:

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Driver | `kwame` | `drive123` |
| Driver | `shiva` | `drive123` |
| Customer | `gerard` | `pax123` |

## 2. How to work through a lesson

Every lesson folder has a `README.md` and a `main.py` that starts with a
`STOP` comment. The same five steps each time:

1. **Run it first**, before reading anything. Click everything.
2. **Read the lesson's README.** It says what changed, and why.
3. **Read the code in the order the `STOP` comment gives.** Look for
   comments that start with `NOTICE` (something worth understanding).
4. **Do every `TRY`.** They are at the bottom of the files. Most of them
   break something on purpose. An error you caused deliberately is one you
   will recognise when you cause it by accident.
5. **Read "What is wrong with this version"** at the end of the README, and
   try to guess the next lesson before you open it.

Two habits for the whole course:

- **Keep the terminal where you can see it.** When a button's method fails,
  tkinter prints the error there and leaves the window open. A button that
  "does nothing" has usually said a great deal in a place you were not
  looking.
- **Compare a lesson with the one before it.** In VS Code, right-click a
  file and choose **Select for Compare**, then right-click the same file in
  the next lesson and choose **Compare with Selected**. The coloured lines
  are the lesson.

The lessons are copies, so feel free to wreck them. If a folder stops
working, the one after it is a clean start.

## 3. The trail

| Stop | Folder | What it adds | The idea |
|---|---|---|---|
| 1 | `lesson01_scaffold` | an empty window | make, describe, wait. `mainloop` |
| 2 | `lesson02_class` | the same window, as a class | `class App(tk.Tk)`. Refactoring. |
| 3 | `lesson03_labels_buttons` | a label and three buttons | widgets, `pack`, `command`, `config` |
| 4 | `lesson04_style_class` | colours and fonts | a class as a box of named values |
| 5 | `lesson05_many_files` | three files | `import`, `if __name__ == "__main__"` |
| 6 | `lesson06_methods_self` | methods that build widgets | `self`, parameters, defaults, type hints |
| 7 | `lesson07_images_paths` | the logo | folders, and paths on Windows and on Mac and Linux |
| 8 | `lesson08_frames_grid_pack` | a header, a form, a status line | `Frame`, `pack` and `grid`, `Entry` |
| 9 | `lesson09_login_form` | a login that cannot be broken | a page as a class, validation, packages |
| 10 | `lesson10_file_crud` | register, and an account page | create, read, update, delete in a text file. Three layers. |
| 11 | `lesson11_menus_roles` | a menu for each kind of user | inheritance twice: `User` and `BasePage` |
| 12 | `lesson12_bookings` | booking, accepting, completing | a second model, keys, the life of a booking |
| 13 | `lesson13_sqlite_tables` | a database, beside the app | `CREATE TABLE` and the rules that keep bad data out |
| 14 | `lesson14_sqlite_crud` | the app moves on to the database | `INSERT`, `SELECT`, `UPDATE`, `DELETE`. SQL injection. |
| 15 | `lesson15_alter_table` | the pickup time we forgot | changing a table that is in use |
| 16 | `lesson16_safe_bookings` | no double bookings | collisions, cancellations, unique indexes |
| 17 | `lesson17_uml_to_code` | no new feature | from use case, activity and class diagrams to code |
| 18 | `lesson18_map_view` | a map on the booking form | a library from outside, kept behind one class |

The lessons fall into five parts:

```mermaid
flowchart LR
    A["1 to 4<br/>one file:<br/>a window, a class,<br/>widgets, a style"]
    B["5 to 8<br/>many files:<br/>imports, methods,<br/>paths, layout"]
    C["9 to 12<br/>the app:<br/>forms, text files,<br/>roles, bookings"]
    D["13 to 16<br/>the database:<br/>tables, CRUD,<br/>changes, collisions"]
    E["17 and 18<br/>looking back,<br/>and one<br/>step further"]
    A --> B --> C --> D --> E
```

Spend the most time on lessons 6, 10 and 16. Lesson 6 is where `self` stops
being a mystery. Lesson 10 is where the app gets its shape. Lesson 16 is
the one that most people get wrong at work.

## 4. How the window grows

One snapshot for each step where the screen changes. Read them left to
right, top to bottom, like a comic strip. Where a lesson is missing, it
changed the code and not the look, and that is the point of that lesson.

| | | |
|---|---|---|
| ![Lesson 1](snapshots/01_scaffold.png) | ![Lesson 3](snapshots/03_labels_buttons.png) | ![Lesson 4](snapshots/04_style.png) |
| **Lesson 1.** An empty window. Lesson 2 looks the same: only the code changed. | **Lesson 3.** A heading, a message and three buttons. | **Lesson 4.** The same widgets, with colours from the `Style` class. Lesson 5 looks the same. |
| ![Lesson 6](snapshots/06_methods.png) | ![Lesson 7](snapshots/07_logo.png) | ![Lesson 8](snapshots/08_layout.png) |
| **Lesson 6.** Buttons built by methods, each showing a fare. | **Lesson 7.** The logo, loaded from the `assets` folder. | **Lesson 8.** A header, a form laid out with `grid`, and a status line. |
| ![Lesson 9](snapshots/09_login.png) | ![Lesson 10](snapshots/10_register.png) | ![Lesson 10](snapshots/10_account.png) |
| **Lesson 9.** The login form, telling the user what is wrong. | **Lesson 10.** Create an account. The first thing saved to a file. | **Lesson 10.** The account page: change a name or password, or delete the account. |
| ![Lesson 11](snapshots/11_register.png) | ![Lesson 11](snapshots/11_customer_menu.png) | ![Lesson 11](snapshots/11_admin_users.png) |
| **Lesson 11.** Registering as a driver. The last box changes with the role. | **Lesson 11.** Each kind of user lands on a menu of their own. | **Lesson 11.** The admin's list of every user. |
| ![Lesson 12](snapshots/12_book.png) | ![Lesson 12](snapshots/12_driver_waiting.png) | ![Lesson 15](snapshots/15_book_time.png) |
| **Lesson 12.** Booking a ride. The window is wider from here. | **Lesson 12.** The driver's list of rides waiting. Lessons 13 and 14 look the same: the storage changed underneath. | **Lesson 15.** The Time box we forgot, and the time in every list. |
| ![Lesson 16](snapshots/16_driver_trips.png) | ![Lesson 16](snapshots/16_admin_bookings.png) |  |
| **Lesson 16.** A driver can give a ride back. | **Lesson 16.** The admin can cancel a booking. | Lesson 17 adds no screen. It explains how the ones you have were designed. |

And the last one, lesson 18, with the map beside the booking form:

![Lesson 18: the booking form with a map](snapshots/18_map.png)

These were taken on a Mac. On Windows the title bar and the buttons are
drawn in the Windows style, and the main button of each page is taxi
yellow, which a Mac will not allow (lesson 4 explains why).

Once somebody is logged in, the screens connect like this. The number is
the lesson in which each one arrives.

```mermaid
flowchart LR
    L["Log in (9)"] --> R["Create an account (10)"]
    R --> L
    L --> CM["Customer menu (11)"]
    L --> DM["Driver menu (11)"]
    L --> AM["Admin menu (11)"]
    CM --> B["Book a ride (12)<br/>time (15), map (18)"]
    CM --> MB["My bookings (12)<br/>cancel (16)"]
    DM --> W["Rides waiting (12)"]
    DM --> T["My trips (12)<br/>give back (16)"]
    AM --> AB["All bookings (12)<br/>cancel (16)"]
    AM --> U["All users (11)"]
    CM --> A["My account (10)"]
    DM --> A
    AM --> A
```

## 5. Where it ends up

By lesson 16 the app looks like this, and every file has one job:

```
main.py                 starts the app. Four lines since lesson 5.
app.py                  the window. Changes page, knows who is logged in.
style.py                the colours, fonts and sizes
widgets.py              small functions that make our widgets look alike
paths.py                where the app's folders are
places.py               the destinations, fares and times
validation.py           checks on what was typed. No tkinter.
models.py               User, Customer, Driver, Admin, Booking. No tkinter, no storage.
database.py             the only file with SQL in it
pages/
    base_page.py        what every page has in common
    login_page.py       one file for each page, or family of pages
    register_page.py
    account_page.py
    customer_page.py
    driver_page.py
    admin_page.py
assets/logo.png         pictures the app shows
data/uba.db             what the app remembers. Made when the app first runs.
```

```mermaid
flowchart TD
    P["pages/  -  the SCREEN<br/>reads boxes, shows messages"]
    V["validation.py<br/>is this text sensible?"]
    S["database.py  -  the STORAGE<br/>and the rules about bookings"]
    M["models.py  -  the THINGS<br/>what a user and a booking are"]
    D[("data/uba.db")]
    P --> V
    P --> S
    P --> M
    S --> M
    S --> D
```

The arrows only point downward. A page may use the database. The database
never knows that a page exists. That one rule is why lesson 14 could
replace the storage by changing two lines, and why lesson 18 could add a
map by adding one file.

## 6. The ideas that keep coming back

Each of these arrives in one lesson and is then used in all the rest.

| Idea | Arrives | In one sentence |
|---|---|---|
| Make it, then place it | 3, 8 | Creating a widget and putting it on the screen are two jobs. |
| One value, one place | 4 | A colour, a path or a fare is written once and given a name. |
| One file, one job | 5 | If you cannot say a file's job in a sentence, split it. |
| Return it or show it, never both | 6 | A method answers a question or does a job. |
| Build paths from the code's own folder | 7 | Never from where the terminal happens to be. |
| A page is a class | 9 | Each screen is a `Frame` in a file of its own. |
| `""` or a message | 9 | Every check reports back the same way, so every form handles it the same way. |
| Read, check, change, show | 9, 12 | Every button's method has the same four steps. |
| Three layers | 10 | Screen, storage and things. Each knows nothing of the one above. |
| Pages ask the app | 10 | A page never imports another page it could ask the app for. |
| Share by inheriting | 11 | What every child has is written once, in the parent. |
| Draw the page again | 11 | After a change, rebuild the page from the data. |
| Point with a key | 12, 13 | A booking holds a username, not a user. |
| Let the database refuse | 13, 14 | Rules in the table cannot be forgotten by a form. |
| Old data never goes away | 15 | Every change must cope with what is already stored. |
| Check and change in one act | 16 | Looking first and writing second leaves a gap. |
| Wrap what is not yours | 14, 18 | The rest of the app talks to your class, not to the library. |

## 7. Quick reference

**Widgets**

| Widget | Is | Read or change it with | Lesson |
|---|---|---|---|
| `tk.Label` | text or a picture | `.config(text=...)` | 3 |
| `tk.Button` | something to click | `command=method`, no brackets | 3 |
| `tk.Frame` | a box for other widgets | | 8 |
| `tk.Entry` | one line of typing | `.get()`, `.insert(0, ...)`, `.delete(0, "end")` | 8 |
| `tk.Radiobutton` | one choice of a few | a shared `tk.StringVar`, `.get()` | 11 |
| `tk.Listbox` | a list to click in | `.curselection()` | 11 |
| `ttk.Combobox` | a dropdown | `.get()`, `<<ComboboxSelected>>` | 12 |
| `messagebox.askyesno` | a yes or no question | returns `True` or `False` | 10 |

**Parameters you will type most**

| Parameter | Type | Meaning |
|---|---|---|
| parent (always first) | a window or frame | what the widget sits inside |
| `text` | `str` | the words shown |
| `font` | `tuple` | `(name, size)` or `(name, size, style)` |
| `bg`, `fg` | `str` | background and text colour, such as `"#FBC02D"` |
| `width` | `int` | width in characters |
| `command` | a function or method | what to call when clicked |
| `side`, `fill`, `expand` | `str`, `str`, `bool` | for `pack` |
| `row`, `column`, `columnspan`, `sticky` | `int`, `int`, `int`, `str` | for `grid` |
| `padx`, `pady` | `int` or a tuple of two | space around the widget, in pixels |

**The six SQL sentences**

| Sentence | Does | Lesson |
|---|---|---|
| `CREATE TABLE IF NOT EXISTS ...` | makes a table | 13 |
| `INSERT INTO t (a, b) VALUES (?, ?)` | adds a row | 14 |
| `SELECT * FROM t WHERE a = ?` | reads rows | 14 |
| `UPDATE t SET a = ? WHERE b = ?` | changes rows | 14 |
| `DELETE FROM t WHERE a = ?` | removes rows | 14 |
| `ALTER TABLE t ADD COLUMN ...` | changes a table | 15 |

And one more that is a rule and not an action: `CREATE UNIQUE INDEX`, in
lesson 16.

## 8. When things go wrong

The general advice is in `uba-basic/README.md`: section 12 covers imports,
types and paths, and section 13 is how to trace an error and where to look
for answers. Read the error from the bottom up. These are the ones you are
most likely to meet in this folder.

| What you see | What it means | Lesson |
|---|---|---|
| The program ends at once and no window appears | `mainloop()` is missing, or `App()` was never called. | 1, 2 |
| `RecursionError: maximum recursion depth exceeded`, or `'App' object has no attribute 'tk'` | `super().__init__()` is missing, or is not the first line of `__init__`. | 2 |
| A widget is missing from the window | It was made and never packed or gridded. | 3 |
| A button acts as soon as the window opens, then never again | `command=self.method()` with brackets. Take them off, or use `lambda:`. | 3, 6 |
| A button does nothing | Look in the terminal. The error is there. | 3 |
| `takes 1 positional argument but 2 were given` | `self` is missing from the `def` line. | 6 |
| `name 'something' is not defined`, inside a class | `self.` is missing in front of it. | 6 |
| `No module named 'style'` | You ran a file from the wrong folder, or ran a page and not `main.py`. | 5, 9 |
| `module 'tkinter' has no attribute 'Tk'` | You have a file of your own called `tkinter.py`. Rename it. | 5 |
| `cannot import name ... (most likely due to a circular import)` | Two of your files import each other. | 10 |
| `couldn't open "...": no such file or directory` | A path built from the terminal's folder. Build it from `__file__`. | 7 |
| No error, and an empty space where a picture should be | The picture was not kept in `self`. | 7 |
| `cannot use geometry manager pack inside ... managed by grid` | `pack` and `grid` used in the same parent. | 8 |
| A number from a box will not add up | `.get()` always gives text. Convert it, after checking it. | 8, 9 |
| A list button acts on the last row when none was clicked | `chosen_row` gave `-1` and it was not checked. | 11 |
| The yellow button is white | You are on a Mac. It ignores `bg` on buttons. | 4 |
| Data you saved is gone after a restart | `commit()` is missing. | 13 |
| `table users already exists` | `IF NOT EXISTS` is missing. | 13 |
| `Incorrect number of bindings supplied` | The values are not a tuple. One value needs a comma: `(username,)`. | 14 |
| Every row changed, not one | An `UPDATE` or `DELETE` with no `WHERE`. | 14 |
| `no such column`, or `has no column named` | The code expects a column the table does not have. | 15 |
| `UNIQUE constraint failed`, `FOREIGN KEY constraint failed` | The database refused. Usually that is it working. | 13, 16 |
| `database is locked` | A connection was left open without `commit()` or `close()`. | 16 |

Where to look things up:

| Page | Use it for |
|---|---|
| <https://docs.python.org/3/library/tkinter.html> | The official tkinter page. Start here. |
| <https://tkdocs.com/tutorial/> | A full tutorial, with a page for each widget. Not official, but widely used. |
| <https://docs.python.org/3/library/sqlite3.html> | The official sqlite3 page. |
| <https://www.sqlite.org/lang.html> | Every SQL sentence sqlite3 understands. |
| <https://docs.python.org/3/library/os.path.html> | Paths. |

## 9. Things the finished app does not do well

Be ready to discuss these. Each lesson has its own list. These are the ones
still standing at the end.

- **Passwords are stored as plain text.** Run `peek.py` and read them.
  `uba-advanced` stores a hash and a salt.
- **The list pages read every booking** and pick out the few they want in
  Python, where a `WHERE` would do it in the database.
- **Nobody is told when something changes.** A customer finds out their
  ride was accepted by looking.
- **The fare depends only on the destination.**
- **It runs on one computer.** Two windows can share the database file.
  Two computers cannot.
- **The window does not adapt** to a small screen.

## 10. Where this sits in the repo

Do `uba-basic` first: it is where `User`, the three kinds of user and
`Booking` come from. `uba-tkinter` is the short road from that console app
to a window, with functions. This folder is the long road, with classes,
and it carries on through text files into sqlite3.

After it, `uba-gui` builds the same screens for a browser, `uba-advanced`
adds proper password storage, and `uba` is the same app as a real system.
The names change a little along the way (a customer is a `Pax` there) and
the shapes do not.
