# Lesson 11 - three kinds of user, three menus

In lesson 10 everybody who logged in saw the same page. A taxi business has
three kinds of people in it, and they want different things: a customer
books, a driver drives, and an admin looks after the system.

This lesson is about **classes that share**. Two families are built, and
both use the same idea you met in `uba-basic` with `User` and `Pax`.

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Driver | `kwame` | `drive123` |
| Driver | `shiva` | `drive123` |
| Customer | `gerard` | `pax123` |

Log in as each of the three. Each lands on a different menu. Then register
a new driver, and watch the last box of the form change when you choose
**Driver**. Finally log in as `admin` and open **All users**.

## What changed from lesson 10

| File | What happened |
|---|---|
| `models.py` | `User` gained three children: `Customer`, `Driver`, `Admin`. |
| `data/users.txt` | Each line now starts with the role and ends with the extra field. |
| `file_store.py` | Reads the new line shape. Its add, update and delete methods are **unchanged**. |
| `pages/base_page.py` | **New.** What every page has in common. |
| `pages/customer_page.py`, `driver_page.py`, `admin_page.py` | **New.** One menu each, and a users list for the admin. |
| `pages/login_page.py`, `register_page.py`, `account_page.py` | Rebuilt on `BasePage`. About half the length. |
| `validation.py` | Two more checks: a phone and a number plate. |
| `app.py` | Chooses the menu from the user's role. |

## 1. The thinking behind each class

Before any code, ask four questions of every class. Write the answers down.
If you cannot answer the first in one sentence, the class is not clear in
your head yet.

1. **What is it?** One sentence.
2. **What does it know?** These become the attributes, the `self.` lines.
3. **What can it do?** These become the methods.
4. **Who does it work with?** These become the imports.

Here are the answers for this lesson's classes.

### The people

| Class | What is it? | Knows | Can do | Works with |
|---|---|---|---|---|
| `User` | Anybody with an account | username, password, name | check a password, describe itself, write itself as a line | nobody |
| `Customer` | A user who books rides | everything a `User` knows, and a phone | describe itself, with the phone | `User` |
| `Driver` | A user who drives | everything a `User` knows, and a plate | describe itself, with the plate | `User` |
| `Admin` | A user who looks after the system | everything a `User` knows | nothing extra | `User` |

The test for inheritance is the words **"is a"**. A customer *is a* user. A
driver *is a* user. So they inherit. A booking is not a user, and a driver
is not a vehicle, so those will never inherit from each other.

What goes in the parent is whatever is true of **all** the children. All
three have a username, so `username` is in `User`. Only a customer has a
phone, so `phone` is in `Customer`.

### The screens

| Class | What is it? | Knows | Can do | Works with |
|---|---|---|---|---|
| `BasePage` | What every page has | its app, its card, which row is next | add a heading, a field, a button, a list. Show a problem. | `widgets`, `Style` |
| `LoginPage` | The login form | its two boxes | check them and log in | `validation`, the app's store |
| `CustomerMenu` | A customer's first page | nothing of its own | send the customer to other pages | the app |
| `DriverMenu` | A driver's first page | nothing of its own | send the driver to other pages | the app |
| `AdminMenu` | An admin's first page | nothing of its own | send the admin to other pages | the app |
| `UsersPage` | The list of every user | the users it is showing | delete the one that is clicked | the app's store |

### The rest

| Class | What is it? | Knows | Can do |
|---|---|---|---|
| `App` | The window and the conductor | the store, who is logged in, which page is showing | change page, log in, log out |
| `FileStore` | The filing clerk | where the file is | create, read, update, delete |
| `Style` | The paint chart | colours, fonts, sizes | nothing. It is only looked at. |

Notice the menus know nothing and do almost nothing. That is correct. A
class does not have to be large to deserve to exist. It has to have **one
clear job**.

## 2. The first family: `User` and its children

```python
class User:
    role = "user"

    def extra(self) -> str:
        return ""

    def to_line(self) -> str:
        return (self.role + "|" + self.username + "|" + self.password + "|"
                + self.name + "|" + self.extra())


class Driver(User):
    role = "driver"

    def __init__(self, username, password, name, plate):
        super().__init__(username, password, name)
        self.plate = plate

    def extra(self) -> str:
        return self.plate
```

Three things are happening.

**A child replaces what is different and keeps the rest.** `Driver` writes
its own `role`, its own `__init__` and its own `extra()`. It does not write
`check_password` or `to_line`. Those are inherited. Replacing a parent's
method with your own is called **overriding**.

**The parent's method uses the child's answers.** `to_line` is written once,
in `User`. When it runs for a driver, `self.role` is `"driver"` and
`self.extra()` is the plate. When it runs for a customer, they are
`"customer"` and the phone. One method, three correct results. Look at
`file_store.py`: its `add_user` never asks what kind of user it was given.

**`Admin` is one line.** It has nothing to add, so it only changes the role
and uses everything else from `User`, including `__init__`.

Now look at `UsersPage` in `pages/admin_page.py`:

```python
for user in self.users:
    lines.append(user.describe())
```

The list holds customers, drivers and an admin. There is no `if`. Each
object answers `describe()` in its own way. This is the same thing you saw
with `show()` in `uba-basic`, and it has a name: **polymorphism**, which
only means "one question, many kinds of answer".

## 3. The second family: `BasePage` and the pages

Open lesson 10's three pages side by side. Each began like this:

```python
super().__init__(parent, bg=Style.BACKGROUND)
self.app = app
card = make_card(self)
card.pack(pady=40)
```

Each had the same `show_problem`. Each counted grid rows by hand. When the
same lines appear in three classes, they belong in a parent.

| Lesson 10 login page, `__init__` | Lesson 11 login page, `build` |
|---|---|
| about 30 lines, six row numbers | 6 lines, no row numbers |

```python
class LoginPage(BasePage):

    def build(self) -> None:
        self.add_heading("Log in")
        self.username_box = self.add_field("Username")
        self.password_box = self.add_field("Password", hide=True)
        self.add_message()
        self.add_button("Log in", self.login_clicked, main=True)
        self.add_button("Create an account", lambda: self.app.show_page(RegisterPage))
```

The page now reads like a description of the form.

**The parent decides when. The child decides what.** A page has no
`__init__` of its own. `BasePage.__init__` does the setting up that every
page needs and then calls `self.build()`. `BasePage`'s own `build` does
nothing. Each child overrides it. So the order of events is fixed in one
place, and a new page cannot get it wrong.

**The row counter.** In lesson 8 a TRY asked you to add a row to the middle
of a form, and you had to renumber everything under it. `BasePage` keeps
`self.row`, and every `add_` method uses it and adds one. Insert a line
anywhere in `build` and the rows sort themselves out.

**Inheritance can be more than one step.** A `LoginPage` is a `BasePage`,
which is a `tk.Frame`. So a login page can be packed like any frame, and
has `add_field` like any of our pages.

## 4. Sending each user to the right menu

After a login, the page calls `self.app.log_in(user)`, exactly as in lesson
10. What the app does next is the new part:

```python
MENUS = {
    "customer": CustomerMenu,
    "driver": DriverMenu,
    "admin": AdminMenu,
}

def show_menu(self) -> None:
    self.show_page(MENUS[self.user.role])
```

A dictionary from a word to a **class**. The role is looked up and the page
class comes back.

### Three ways to write that, and how to choose

```python
# 1. an if chain
if self.user.role == "customer":
    self.show_page(CustomerMenu)
elif self.user.role == "driver":
    self.show_page(DriverMenu)
elif self.user.role == "admin":
    self.show_page(AdminMenu)

# 2. a dictionary (ours)
self.show_page(MENUS[self.user.role])

# 3. ask the object
self.show_page(self.user.menu_page())
```

| Way | Good | Not so good |
|---|---|---|
| `if` chain | plain, nothing new to learn | grows by two lines for each role, and is easy to copy into three places |
| Dictionary | the whole answer is visible in one table | you have to know a class can be a value |
| Ask the object | no lookup at all | `models.py` would have to import the pages. A `Driver` would know about windows. That breaks the layer rule of lesson 10. |

The third looks the most "object oriented", and it is the wrong choice
here. A model must not know about screens. Good design is often choosing
the plainer option because the clever one costs too much elsewhere.

## 5. Each page knows who it is talking to

On `CustomerMenu`, the code uses `self.app.user.phone`. That would be an
error for a driver, who has no phone attribute. It is safe because the only
road to `CustomerMenu` is through `MENUS`, and `MENUS` only sends customers
there.

Compare `AccountPage`, which all three roles can open. It uses only what
every `User` has: `name`, `username`, `describe()`. **A page shared by
everybody may only use what everybody has.**

## 6. New widgets in this lesson

| Widget | What it is | How it is read |
|---|---|---|
| `tk.Radiobutton` | round buttons, of which one can be chosen | through a shared `tk.StringVar`: `self.role.get()` |
| `tk.Listbox` | a list of lines the user can click | `box.curselection()`, wrapped up as `self.chosen_row(box)` |

A **`StringVar`** is a small box holding one piece of text that several
widgets can share. Both radio buttons are given the same one. Clicking a
button puts its `value` in the box.

A **`Listbox`** shows text only. So the page keeps the real objects in
`self.users`, in the same order as the rows. Row 2 on the screen is
`self.users[2]`. `chosen_row` gives `-1` when nothing is clicked, and that
must always be checked: in Python, item `-1` of a list is the *last* item.

## 7. Draw the page again

After the admin deletes a user, the page does not remove one row from the
box. It asks for itself again:

```python
self.app.show_page(UsersPage)
```

The new page reads the file and builds its list from scratch. It is the
window version of the console app printing the menu again after every
choice. The screen can never disagree with the data, because the screen is
always made from the data.

## Exercises

1. On the admin menu, show how many customers and how many drivers there
   are. You will need an `if` on `user.role`. Could you avoid it?
2. Add a fourth kind of user, `Dispatcher`, with a `shift` ("day" or
   "night"). List every file you had to touch. Was `file_store.py` one of
   them?
3. Let a customer change their phone number on the account page. The page
   is shared by all three roles. How will you show the box only to a
   customer?
4. Add a method `initials()` to `User` that returns `"GR"` for Gerard
   Ragbir. Show it in the header. How many classes can now do this?
5. Write the four-question table from part 1 for a class we do not have
   yet: `Booking`. Do it before you open lesson 12, and compare.

## What is wrong with this version

- **The menus are empty.** There is nothing to book and nothing to drive.
- **Deleting a user is final and has no trace.** Soon users will have
  bookings. What should happen to a deleted customer's bookings?
- Everything from lesson 10 about the text file is still true.

Next: [lesson12_bookings](../lesson12_bookings/).
