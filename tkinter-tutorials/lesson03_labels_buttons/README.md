# Lesson 3 - labels and buttons

The scaffold is a class. Now we hang the first things on it: a heading, a
message, and three buttons that do something.

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

Click **Book a ride** a few times, then **Start again**, then **Exit**.
Nothing is booked yet. The button only counts. Booking for real is lesson 12.

## What changed from lesson 2

`__init__` grew, and the class gained two methods. Nothing outside the class
changed at all: the last two lines are still `app = App()` and
`app.mainloop()`. That is the first payoff of the class. The new things went
*inside* it.

## The ideas

**1. Make it, then pack it.**

```python
heading = tk.Label(self, text="UBA Taxi Booking")   # make
heading.pack(pady=20)                               # put it in the window
```

`pack()` places a widget underneath whatever was packed before it. So the
order of your lines is the order on the screen, top to bottom. Lesson 8 shows
the other ways to place things.

**2. Every widget is told its parent first.**
The first thing in the brackets says what the widget sits inside. For now
that is always `self`, the window. From lesson 8 it will often be a frame.

**3. A button is given a method without brackets.**

```python
tk.Button(self, text="Book a ride", command=self.book_clicked)     # right
tk.Button(self, text="Book a ride", command=self.book_clicked())   # wrong
```

Without brackets you hand the button the method itself, to call later. With
brackets you call it now and hand the button whatever it gave back, which is
nothing. The button then does nothing for ever.

**4. Keep a widget in `self` only if you need it again.**

| Written as | Lives for | Use it when |
|---|---|---|
| `heading = tk.Label(...)` | until `__init__` ends | nobody needs to find the widget again |
| `self.message = tk.Label(...)` | as long as the app | another method must change it or read it |

The label stays on the screen either way. What ends is the *name* you could
use to reach it. `book_clicked` can find `self.message` because both methods
share the same `self`. It could never find a plain `message`.

**5. `.config(...)` changes a widget that is already there.**
`self.message.config(text="...")` is how a window "prints" something new. You
do not make a second label. You change the one you have.

## The parameters, and their types

Here is what went in the brackets in this lesson. Keep this table. The same
names come back on almost every widget.

| Parameter | What it does | Type | Example |
|---|---|---|---|
| (first) | the parent the widget sits inside | a window or a frame | `self` |
| `text` | the words shown | `str` | `"Book a ride"` |
| `font` | the lettering | a tuple: name, size, style | `("Arial", 20, "bold")` |
| `width` | how wide, **in characters** for a label or button | `int` | `20` |
| `command` | what to call when clicked (buttons only) | a function or method, no brackets | `self.book_clicked` |
| `pady` (in `pack`) | empty space above and below, in pixels | `int` | `10` |
| `padx` (in `pack`) | empty space left and right, in pixels | `int` | `10` |

Notice `str(self.rides)` in `book_clicked`. `text` wants a `str` and
`self.rides` is an `int`, so we convert it, the same as before a `print` with
`+` in the console app.

## The shape of every click

Read `book_clicked`. It does three things, and nearly every method you write
for a button will do the same three:

1. **change** something the app remembers (`self.rides`)
2. **work out** what should now be shown
3. **update the screen** with `.config(...)`

## Do the TRYs

The third one is important. When a method fails, tkinter prints the error in
the terminal and **keeps the window open**. From now on, always work with the
terminal where you can see it. A button that "does nothing" has usually
printed an error you are not looking at.

## What is wrong with this version

Look at the font: `("Arial", 20, "bold")` is typed straight into the label.
The button width `20` is typed three times. The app is still grey. When we
have ten screens, changing the look of the app would mean hunting through all
of them. The next lesson puts the look of the app in one place.

Next: [lesson04_style_class](../lesson04_style_class/).
