# Lesson 1 - the scaffold

We start with the smallest program that opens a window and keeps it open.
There is no taxi app in it yet. Builders put up a scaffold before the first
brick, and this is ours.

## Run it

From inside this folder:

```
python main.py            Windows
python3 main.py           Mac and Linux
```

An empty window opens. Close it, and look at the terminal. A message was
printed **after** you closed the window. Keep that in mind while you read.

## The whole program

```python
import tkinter as tk

window = tk.Tk()                      # 1. make the window
window.title("UBA Taxi Booking")      # 2. describe it
window.geometry("520x680")
window.mainloop()                     # 3. show it, and wait
```

Three jobs: make, describe, wait. Every tkinter program you will ever read
has these three jobs in this order, however large it is.

## The ideas

**1. `tk.Tk()` makes the main window, and there is only one.**
Later the app will seem to have many screens: a login, a menu, a booking
form. They will all be drawn inside this one window.

**2. `mainloop()` is a loop you did not have to write.**
In the console app you wrote `while True:` to show the menu again and again.
`mainloop()` is that loop. It goes round and round asking "has anything been
clicked? has a key been pressed? does the window need drawing again?" until
the window is closed. That is why the `print` only ran at the end.

**3. Nothing happens until something happens.**
A console program runs from the top to the bottom. A window program sets
everything up and then waits. From here on, most of the code we write will be
"when this is clicked, do that". This is called **event-driven** programming,
and it is the biggest change in thinking between the console and a GUI.

## What each line takes

| Line | What goes in the brackets | Type |
|---|---|---|
| `tk.Tk()` | nothing | |
| `window.title("...")` | the words for the title bar | `str` |
| `window.geometry("520x680")` | width, the letter `x`, height | `str`, not two numbers |
| `window.mainloop()` | nothing | |

The size being text catches everybody once. `window.geometry(520, 680)` is an
error. It is one piece of text with an `x` in the middle.

## Do the TRYs

They are at the bottom of `main.py`. Do all four before you move on. The
second one is the most common mistake of the first week, and it is better to
make it now, on purpose.

## What is wrong with this version

Nothing, yet. It is seven lines. But look at where `window` lives: it is a
loose variable at the top level of the file. When the app has thirty widgets
and twenty functions, they will all be loose in the same way, and every
function will have to reach out for them. The next lesson gives them a home.

Next: [lesson02_class](../lesson02_class/).
