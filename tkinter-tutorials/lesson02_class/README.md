# Lesson 2 - the scaffold becomes a class

Run this lesson and you will see exactly what you saw in lesson 1. That is
the point. We change **how the code is arranged** and nothing else, so that
you can see the new arrangement without anything else moving.

Changing the shape of code without changing what it does is called
**refactoring**. You will do it several times in this course. The rule is
always the same: run it before, run it after, and it must behave the same.

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

## Before and after

```python
# lesson 1                               # lesson 2
import tkinter as tk                     import tkinter as tk

                                         class App(tk.Tk):
                                             def __init__(self):
window = tk.Tk()                                 super().__init__()
window.title("UBA Taxi Booking")                 self.title("UBA Taxi Booking")
window.geometry("520x680")                       self.geometry("520x680")

                                         app = App()
window.mainloop()                        app.mainloop()
```

Read across each row. `tk.Tk()` became `super().__init__()`. Every `window.`
became `self.`. One new line, `app = App()`, makes the object.

## The ideas

**1. `class App(tk.Tk)` is inheritance, the same as `class Pax(User)`.**
In `uba-basic`, a `Pax` got a username, a password and `check_password()`
from `User` without writing them again. Here, `App` gets a title bar, a
size, a close button and `mainloop()` from `tk.Tk` without writing them
again. An `App` **is a** window.

**2. `self` is the window.**
Outside the class we called the window `window`, then `app`. Inside the
class it has no name of its own, so Python gives us `self`: "the object this
code is running for". `self.title(...)` inside the class and `app.title(...)`
outside it are the same call on the same window. Lesson 6 takes `self` apart
slowly. For now, read it as "this app".

**3. A class is a pattern. `App()` makes the thing.**
If you delete the line `app = App()`, the program runs, makes nothing, and
ends. Writing a class never does anything by itself.

## Why bother?

It is a fair question, because the class version is longer. Three reasons,
and you will feel each of them within a few lessons:

1. **Everything has a home.** The labels, the buttons and the functions that
   react to them will all live inside `App`, and reach each other through
   `self`. No loose variables.
2. **The pieces can be moved.** A class can be lifted into a file of its own
   in one cut and paste. We do that in lesson 5.
3. **The pattern repeats.** Every screen of the app will be a class built the
   same way. Learn the shape once.

## Another way to think about it

There are two ways to connect a class to a window. You will see both in
other people's code.

```python
class App(tk.Tk):                 # "is a": the App IS the window
    def __init__(self):
        super().__init__()
        self.title("UBA")

class App:                        # "has a": the App HAS a window inside it
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("UBA")
```

Both work. With the second you write `self.window.` in front of everything,
and `app.window.mainloop()` at the end. We use the first because it is
shorter and because our screens will use the same idea later. When you read a
tutorial that uses the second, you now know it is the same program with one
extra word.

## Do the TRYs

The first one produces an error worth meeting on purpose. Depending on your
version of Python the last line is `RecursionError: maximum recursion depth
exceeded` or `'App' object has no attribute 'tk'`. Neither mentions
`super()`. Both mean the same thing: "you used the window before `tk.Tk`
had made it". When a class that inherits from a tkinter class fails in a
way that makes no sense, check that `super().__init__()` is there, and is
the first line.

Next: [lesson03_labels_buttons](../lesson03_labels_buttons/).
