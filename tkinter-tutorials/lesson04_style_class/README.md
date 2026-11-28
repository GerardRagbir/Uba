# Lesson 4 - a style class

The app works and it is grey. This lesson gives it the UBA colours. The
lesson is not really about colour. It is about a habit: **a value that is
used in many places is written in one place.**

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

Same three buttons. The window is cream, the main button is taxi yellow, and
the message turns green when a ride is counted.

## What changed from lesson 3

| Part | What happened |
|---|---|
| `class Style` | **New.** Every colour, font and size, each with a name. |
| `class App` | Each widget now takes its look from `Style`. The methods are the same. |

## The ideas

**1. A class can be a box of named values.**

```python
class Style:
    YELLOW = "#FBC02D"
    FONT_HEADING = ("Arial", 20, "bold")
    PAD = 10
```

There is no `__init__` and no `self`, so these are **class attributes**. They
belong to the class, not to any one object. You read them through the class
name: `Style.YELLOW`. You never write `Style()`.

Compare the two kinds side by side:

| | Written | Belongs to | Read as |
|---|---|---|---|
| Instance attribute | `self.rides = 0` inside `__init__` | one object | `self.rides` |
| Class attribute | `YELLOW = "#FBC02D"` directly under `class` | the class itself | `Style.YELLOW` |

Every `App` object would have its own `rides`. There is only ever one
`Style.YELLOW`.

**2. Why names beat values.**

Suppose the heading said `fg="#212121"` and so did nine other labels.

- To change the colour you would change ten lines, and miss one.
- A typing mistake, `"#212112"`, is still a real colour. Python would say
  nothing and one label would be slightly wrong for ever.
- Nobody reading `"#212121"` knows what it is *for*.

With `fg=Style.TEXT` there is one line to change, a spelling mistake is an
error Python reports at once, and the name says what the colour is for. The
last TRY in `main.py` shows you the second point.

**3. Name things by their job, not their value.**
`Style.ERROR` is better than `Style.RED`. One day the error colour may become
orange, and a variable called `RED` holding orange is a small lie. `YELLOW`
breaks this rule and is there for you to fix in the exercises below.

**4. `bg` and `fg`.**
Two new parameters, both `str`:

| Parameter | Short for | What it colours |
|---|---|---|
| `bg` | background | behind the text |
| `fg` | foreground | the text itself |

A widget does not take the colour of its parent. A label on a cream window
is still grey until you tell it `bg=Style.BACKGROUND`. This is why the `bg`
line is repeated so often, and why lesson 6 wraps it up in a method.

## If you are on a Mac

On a Mac, a `tk.Button` ignores `bg`. The system draws its own buttons and
will not let tkinter colour them, so your yellow button stays white. Your
code is right. On Windows and Linux the button is yellow. For this reason the
app never puts white text on a button: on a Mac it would vanish.

## Things to try after the TRYs

1. Rename `YELLOW` to a name that describes its job. How many lines change?
2. Add a "dark mode": a second class, `DarkStyle`, with the same names and
   different values. What is the smallest change that makes the app use it?

## What is wrong with this version

The file now holds two classes that have nothing to do with each other. One
is about how things look, the other about what the app does. It is 100 lines
and it will soon be 1000. The next lesson splits it into files.

Next: [lesson05_many_files](../lesson05_many_files/).
