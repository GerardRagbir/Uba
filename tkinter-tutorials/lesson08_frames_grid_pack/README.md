# Lesson 8 - frames, pack and grid

Until now every widget has gone into the window in one column, top to
bottom. This lesson gives the window a proper shape: a dark bar across the
top with the logo, a form in the middle with labels **beside** their boxes,
and a status line along the bottom.

Three new things make that possible: `Frame`, more of `pack`, and `grid`.

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

Type `Arima` and `2`, and click the button. Then drag the corner of the
window larger and smaller, and watch which parts stretch and which do not.

## What changed from lesson 7

| File | What happened |
|---|---|
| `app.py` | `__init__` now calls three `build_...` methods. The `add_...` methods became `make_...` methods. A form with two text boxes replaced the row of buttons. |
| `paths.py`, `style.py`, `main.py`, `assets/` | Not changed. |

## 1. A frame is a box for other widgets

A `Frame` shows nothing itself. It is a container. You put widgets in it by
naming the frame as their parent:

```python
header = tk.Frame(self, bg=Style.DARK)      # the frame's parent is the window
header.pack(side="top", fill="x")

tk.Label(header, text="UBA").pack(side="left")    # the label's parent is the frame
```

That first argument, the parent, has been `self` in every lesson so far. Now
you can see what it was for. The widgets form a family tree:

```mermaid
flowchart TD
    W["App (the window)"] --> H["header (Frame)"]
    W --> S["status (Label)"]
    W --> B["body (Frame)"]
    H --> L1["logo (Label)"]
    H --> L2["title (Label)"]
    B --> C["card (Frame)"]
    C --> F1["labels, text boxes, button"]
```

**Each frame is laid out on its own, as if it were a small window.** The
header is packed at the top of the window. Inside the header, the logo and
title are packed to the left. The two decisions do not affect each other.
That is how a complicated screen is built from simple pieces: frames inside
frames, each one easy.

## 2. `pack`: stack things along one side

`pack` places widgets one after another against a side of their parent. You
have used it with no arguments since lesson 3. Here is the rest.

| Parameter | Type | Values | Meaning |
|---|---|---|---|
| `side` | `str` | `"top"` (the default), `"bottom"`, `"left"`, `"right"` | which side to stack against |
| `fill` | `str` | `"x"`, `"y"`, `"both"` | stretch to fill the width, the height, or both |
| `expand` | `bool` | `True`, `False` | claim any space that nobody else wanted |
| `padx`, `pady` | `int`, or a tuple of two | `10`, `(0, 15)` | space outside the widget. A tuple is (before, after). |
| `anchor` | `str` | `"n"`, `"s"`, `"e"`, `"w"`, `"center"` | which edge to sit against when there is room to spare |

The window uses three `pack` calls, and they are the recipe for nearly every
app window you will ever build:

```python
header.pack(side="top", fill="x")                       # a bar across the top
self.status.pack(side="bottom", fill="x")               # a bar across the bottom
self.body.pack(side="top", fill="both", expand=True)    # everything in between
```

`fill` and `expand` are easy to mix up:

- `expand=True` asks for the **space**.
- `fill` stretches the **widget** to cover the space it was given.

The body has both, so it gets the spare space and covers it. The header has
only `fill="x"`, so it is as wide as the window and no taller than its
contents.

**Order matters.** `pack` hands out space in the order of your lines. That
is why the status bar is packed before the body: do the third TRY to see what
happens when it is not.

## 3. `grid`: rows and columns

`pack` is poor at forms. A label beside a box, and the next label lined up
under the first, needs a table. `grid` is that table.

```python
label.grid(row=1, column=0, sticky="e")
box.grid(row=1, column=1)
```

| Parameter | Type | Meaning |
|---|---|---|
| `row` | `int` | which row, counting from 0 at the top |
| `column` | `int` | which column, counting from 0 at the left |
| `columnspan` | `int` | stretch across this many columns |
| `rowspan` | `int` | stretch down this many rows |
| `sticky` | `str` | which sides of the cell to hold on to: any of `"n"`, `"s"`, `"e"`, `"w"` together |
| `padx`, `pady` | `int`, or a tuple of two | space outside the widget |

You do not declare the table. It appears as you use it. A column is as wide
as its widest widget, and a row as tall as its tallest.

`sticky` uses compass points. A widget smaller than its cell floats in the
middle unless you tell it otherwise:

| `sticky` | The widget |
|---|---|
| (nothing) | sits in the middle of its cell |
| `"e"` | sits against the right. Good for a label beside a box. |
| `"w"` | sits against the left |
| `"ew"` | stretches from left to right. Good for a wide button. |
| `"nsew"` | fills the whole cell |

Draw the table on paper before you write a form. There is one in the
comments of `build_body`. Number the rows and columns, then write one `grid`
line for each widget.

## 4. The rule: one parent, one method

**Inside one parent, use `pack` or `grid`. Never both.** If you break the
rule, tkinter stops with an error that explains it (the last TRY), and older
versions simply froze.

Different parents may differ. Our card is *packed* into the body, and its
children are *gridded* into the card. That is the normal arrangement:

| Use | For |
|---|---|
| `pack` | the big blocks of a window, and simple stacks of things |
| `grid` | forms, and anything that must line up in two directions |

There is a third method, `place`, which puts a widget at exact pixel
coordinates. Avoid it. It breaks as soon as the window changes size or the
font is different on another computer.

## 5. `Entry`: the text box

```python
self.destination_box = tk.Entry(card)       # make it, and keep it in self
...
place = self.destination_box.get()          # later: read it
```

An `Entry` is the `input()` of a window, with one large difference in
**time**. `input()` asks and waits right there. An `Entry` is drawn when the
window is built and read much later, when a button is clicked. So the box is
kept in `self`, and the reading happens in a different method.

| | Type | Meaning |
|---|---|---|
| `box.get()` | returns `str` | what is in the box now. Always text. |
| `box.insert(0, "text")` | | put text in the box, starting at position 0 |
| `box.delete(0, "end")` | | empty the box |
| `width` | `int` | width in characters |
| `show` | `str` | a character to show in place of each one typed. `show="*"` for passwords. |

## 6. Make it, then place it: two separate jobs

Compare the helper methods with lesson 7:

```python
# lesson 7                                 # lesson 8
def add_label(self, text, colour):         def make_label(self, parent, text, colour):
    label = tk.Label(self, ...)                return tk.Label(parent, ...)
    label.pack(pady=Style.PAD)
    return label
```

The old method made the label **and** packed it into the window. That was
fine while everything was packed into the window. Now a label may go into
any frame, with `pack` or with `grid`, so the method takes the parent and
leaves the placing to whoever called it:

```python
self.make_label(card, "Destination").grid(row=1, column=0, sticky="e")
```

When a method does two jobs and you need only one of them, split it.

## Do the TRYs

All six, in `app.py`. The first two matter most. Type `arima` with a small
letter, then leave the passengers box empty. One gives a wrong answer and
the other gives an error in the terminal while **the window shows the user
nothing at all**.

## What is wrong with this version

The form trusts whatever is typed. The user is never told what they did
wrong, and from where they sit the button simply does not work. Checking
what was typed, and saying so kindly, is called **validation**. It is the
next lesson, and we start with the form every app needs first: the login.

Next: [lesson09_login_form](../lesson09_login_form/).
