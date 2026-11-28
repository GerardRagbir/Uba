# Lesson 6 - methods, self, parameters and types

In lesson 5 every label took four lines and every button took three. This
lesson gathers that repeated work into **methods**, and uses them to answer
four questions that are usually left vague:

1. What is a method, and how is it different from a function?
2. What exactly is `self`?
3. What are the things in the brackets, and which of them may I leave out?
4. What do `: str` and `-> int` mean?

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

Each button shows a fare. The last trip button asks for a place we do not
serve, and the message turns red.

## What changed from lesson 5

| File | What happened |
|---|---|
| `style.py` | Not changed. |
| `main.py` | Not changed. |
| `app.py` | `__init__` shrank to ten short lines. Six methods were added. A `FARES` dictionary was added at the top. |

## 1. A method is a function that belongs to a class

```python
def fare_for(place, passengers):           # a function: stands alone
    ...

class App(tk.Tk):
    def fare_for(self, place, passengers): # a method: inside a class
        ...
```

Two differences. A method is written inside a class, one step in. And its
first parameter is always `self`.

You call them differently too:

```python
fare_for("Arima", 2)            # a function: just its name
app.fare_for("Arima", 2)        # a method: an object, a dot, then its name
```

## 2. What `self` is

`self` is **the object the method was called on**. Nothing more.

Look at the two lines above. The method was defined with three parameters,
`self`, `place` and `passengers`, and called with two values. Python filled
in the first one for you. It turned

```python
app.fare_for("Arima", 2)
```

into

```python
App.fare_for(app, "Arima", 2)
```

The thing in front of the dot became `self`. That is the whole trick. You can
type the second form yourself and it works. Nobody does, because the first is
shorter.

So inside a method:

| You write | It means |
|---|---|
| `self.message` | this app's message label |
| `self.fare_for(...)` | call this app's `fare_for` method |
| `self.say(...)` | call this app's `say` method |
| `fare_for(...)` with no `self.` | look for a loose function called `fare_for`. There is none: `NameError`. |

`self` is how the methods of an object find each other and find the things
the object remembers. It is why `show_fare` can call `fare_for` and then
`say`, and why `say` can reach a label that `__init__` made.

The name `self` is a habit, not a rule of the language. Python would accept
`this` or `me`. Every Python programmer writes `self`, so you should too.

**The two classic mistakes**, both with strange error messages:

| You forgot | Python says | Why |
|---|---|---|
| `self` in the `def` line: `def say(text):` | `takes 1 positional argument but 2 were given` | You passed one value. Python added `self` in front. The method only had room for one. |
| `self.` when calling: `fare_for(place)` | `name 'fare_for' is not defined` | Without `self.` Python looks outside the class. |

When an error says you gave one more argument than you can count, the
missing word is `self`.

## 3. Parameters: what goes in the brackets

Here is one `def` line, taken apart:

```python
def show_fare(self, place: str, passengers: int = 1) -> None:
```

| Piece | Meaning |
|---|---|
| `self` | this app. Filled in by Python. |
| `place: str` | **Required.** You must give a place. It should be text. |
| `passengers: int = 1` | **Optional.** It should be a whole number. Leave it out and it is `1`. |
| `-> None` | The method gives nothing back. |

A **parameter** is the name in the `def` line. An **argument** is the value
you send when you call. `place` is a parameter. `"Arima"` is an argument.

There are two ways to send arguments, and the buttons in `__init__` use both:

```python
self.show_fare("Arima")                              # by position: 1st is place
self.show_fare("Arima", 3)                           # by position: 2nd is passengers
self.show_fare(passengers=2, place="Piarco Airport") # by name: any order
```

By position, the order decides which is which. By name, you say which is
which, so the order does not matter. You have been using both since lesson 3
without being told: in `tk.Label(self, text="Hello")`, `self` is sent by
position and `text` by name.

Three rules:

- Required parameters come first in the `def` line. Optional ones, with `=`,
  come after.
- When calling, arguments by position come first, then arguments by name.
- A default is used only when you send nothing for that parameter.

## 4. Types: what `: str` and `-> int` mean

They are **type hints**. They tell the reader what kind of value is expected
and what kind comes back.

| Hint | The value should be | Example |
|---|---|---|
| `str` | text | `"Arima"` |
| `int` | a whole number | `3` |
| `float` | a number with a decimal point | `7.5` |
| `bool` | `True` or `False` | `True` |
| `list` | a list | `["Arima", "Couva"]` |
| `dict` | a dictionary | `{"Arima": 90}` |
| `tk.Label` | a label widget | what `add_label` returns |
| `None` (after `->`) | nothing is returned | `say` |

**Python does not check them.** A hint is a note, not a guard. The third TRY
in `app.py` passes `"3"` where an `int` is expected. Python runs it without
complaint, and `90 * "3"` quietly gives... try it and see.

So why write them?

- **They are documentation that cannot go missing.** The `def` line tells you
  how to call the method without reading its body.
- **Your editor reads them.** VS Code will underline `show_fare("Arima", "3")`
  and will suggest the right methods after you type a dot.
- **They make you decide.** "Does this return the fare, or show it?" is a
  question you must answer before you can write `-> int` or `-> None`.

## Return it, or show it? Never both

Look at `fare_for` and `show_fare`. One **works out** the fare and returns
it. The other **shows** it. They are separate on purpose.

`uba-tkinter` could not reuse the `show()` methods from the console app,
because they printed where they should have returned. `fare_for` cannot fall
into that trap. It does not know there is a screen at all, so a booking form,
a receipt and a test can all use it.

A method should either answer a question (`-> int`, `-> str`, `-> bool`) or
do a job (`-> None`). When one method does both, split it.

## The widget parameters so far, with types

| Parameter | Type | Used on | Meaning |
|---|---|---|---|
| parent (first) | a window or frame | everything | what the widget sits inside |
| `text` | `str` | Label, Button | the words shown |
| `font` | `tuple` | Label, Button | `(name, size)` or `(name, size, style)` |
| `bg`, `fg` | `str` | everything | background and text colour |
| `width` | `int` | Label, Button | width in characters |
| `command` | a function, no brackets | Button | what to call when clicked |
| `padx`, `pady` | `int` | `pack()` | space around the widget, in pixels |

## Do the TRYs

All five are in `app.py`. The second and fourth make the two classic
mistakes from the table in part 2, on purpose.

## What is wrong with this version

It is all text. A taxi app with no picture of a taxi. Adding a picture
sounds like one line, and it is. But it raises a question we have dodged so
far: when the code says "open this file", **where does the computer look?**

Next: [lesson07_images_paths](../lesson07_images_paths/).
