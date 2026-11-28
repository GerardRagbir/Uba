# Lesson 7 - images, folders and paths

The app gets its logo. Showing a picture takes two lines of tkinter. Finding
the picture is the real lesson, because "file not found" is the error that
costs beginners more evenings than any other.

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

The logo is at the top of the window, and it is also the small icon in the
window's title bar (or the taskbar, or the Dock on a Mac).

## What changed from lesson 6

| File | What happened |
|---|---|
| `assets/logo.png` | **New.** The picture, in a folder of its own. |
| `paths.py` | **New.** The one file that knows where things are. |
| `where_am_i.py` | **New.** An experiment for this lesson. Not part of the app. |
| `app.py` | Two new methods, `load_image` and `add_image`. |
| `style.py`, `main.py` | Not changed. |

## 1. How the folder is laid out

```
lesson07_images_paths/
    main.py              the file you run
    app.py               code
    style.py             code
    paths.py             code
    assets/              things the app SHOWS: pictures, icons
        logo.png
```

Code and pictures do not share a folder. The usual names are:

| Folder | Holds | Changes while the app runs? |
|---|---|---|
| `assets/` | pictures, icons, sounds. Made by you, shipped with the app. | No |
| `data/` | what the app remembers: users, bookings. Arrives in lesson 10. | Yes |

Keep that difference in mind. You can replace `assets/` with a fresh copy at
any time. Replacing `data/` deletes somebody's bookings.

## 2. Two kinds of path

A **path** is the address of a file. There are two kinds.

**An absolute path** starts from the top of the disk and names every folder
on the way down. It means the same thing wherever you are.

```
C:\Users\you\Desktop\CTS-2026\tkinter-tutorials\lesson07_images_paths\assets\logo.png     Windows
/home/you/CTS-2026/tkinter-tutorials/lesson07_images_paths/assets/logo.png                Linux
/Users/you/Desktop/CTS-2026/tkinter-tutorials/lesson07_images_paths/assets/logo.png       Mac
```

**A relative path** starts from "here".

```
assets\logo.png           Windows
assets/logo.png           Mac and Linux
```

And that is the trap. **"Here" is not the folder your code is in. It is the
folder your terminal was in when you pressed Enter.** That folder is called
the **current working directory**, or cwd.

Prove it to yourself. Open `where_am_i.py`, read the instructions at the
top, and run it from two different folders. On the second run the relative
path stops working, and the file never moved.

This is why a program "works on my computer" and fails on the next one, and
why it works from the terminal and fails from the Run button in an editor,
which may start in a different folder.

## 3. Windows and Unix-like paths

Windows writes paths one way. Mac and Linux, the "Unix-like" systems, write
them another.

| | Windows | Mac and Linux |
|---|---|---|
| Separator between folders | `\` backslash | `/` forward slash |
| Top of the disk | a drive letter: `C:\` | a single `/` |
| Your own folder | `C:\Users\you` | `/Users/you` (Mac), `/home/you` (Linux) |
| Capital letters | `Logo.PNG` and `logo.png` are the **same** file | they are **different** files |
| This folder | `.` | `.` |
| The folder above | `..` | `..` |
| Show where the terminal is | `cd` | `pwd` |
| List the folder | `dir` | `ls` |

Three problems come out of that table.

**The backslash means something else in Python.** Inside quotes, `\n` is a
new line and `\t` is a tab. So this Windows path is broken before it is ever
used:

```python
path = "C:\Users\you\new\table.png"     # \n and \t are swallowed
```

**Capital letters.** You save the picture as `Logo.png` and write
`"logo.png"` in the code. On Windows it works. You send it to a classmate on
Linux, or put it on a server, and it fails. Keep every file and folder name
in lower case with no spaces, and the problem cannot happen.

**A path typed for one system is wrong on the other.** `"assets\logo.png"`
means nothing on a Mac.

## 4. The fix for all of it

Never type a separator. Never type a path that starts at your own user
folder. Build the path from the code's own location:

```python
import os

APP_FOLDER = os.path.dirname(os.path.abspath(__file__))
logo = os.path.join(APP_FOLDER, "assets", "logo.png")
```

| Piece | What it gives |
|---|---|
| `__file__` | the path of the file this line is written in. Python fills it in. |
| `os.path.abspath(...)` | the same path, made absolute |
| `os.path.dirname(...)` | the path with the last part taken off: the folder |
| `os.path.join(a, b, c)` | the pieces joined with the right separator for this computer |

The result is absolute, so the terminal's folder does not matter. It is
built on the spot, so it is right on every computer. And `os.path.join`
chooses `\` or `/` for you.

That is the whole of `paths.py`. Open it now. From here on, every other file
in the app asks `paths.py` and never builds a path itself.

When you really must type a Windows path by hand, in a quick experiment,
there are three safe ways:

```python
r"C:\Users\you\logo.png"       # r for raw: backslashes are left alone
"C:\\Users\\you\\logo.png"     # each backslash doubled
"C:/Users/you/logo.png"        # forward slashes. Python accepts them on Windows.
```

## Another way to think about it: `pathlib`

Newer Python code often uses `pathlib` for the same job. You will meet it in
other people's projects, so recognise it:

```python
from pathlib import Path

APP_FOLDER = Path(__file__).resolve().parent
logo = APP_FOLDER / "assets" / "logo.png"       # / joins the pieces
```

Same idea, different spelling. Here `/` is not a separator typed into text.
It is an operator that joins path pieces, and it produces `\` on Windows. We
use `os.path` because `uba-basic` already taught it. Exercise 3 below asks
you to rewrite `paths.py` this way.

## 5. Showing the picture

```python
self.logo = tk.PhotoImage(file=path)                 # load it
tk.Label(self, image=self.logo).pack()               # show it in a label
```

| Parameter | Type | Meaning |
|---|---|---|
| `file` (PhotoImage) | `str` | the path of a PNG or GIF file |
| `image` (Label, Button) | a `tk.PhotoImage` | the picture to show, in place of `text` |

Two things to know.

**tkinter reads PNG and GIF, not JPG.** Give it a `.jpg` and you get
`couldn't recognize data in image file`. Convert the picture to PNG, or
install the Pillow library, which is beyond this lesson.

**The picture must be kept in `self`.** This is the most famous trap in
tkinter, and the first TRY in `app.py` walks you into it:

```python
logo = tk.PhotoImage(file=path)          # a local variable
tk.Label(self, image=logo).pack()
# __init__ ends, "logo" is forgotten, Python throws the picture away,
# and the label is left showing nothing. No error.
```

A label does not hold on to its picture. If no variable is still holding
it when the method ends, Python tidies it away. `self.logo` lives as long
as the app, so the picture does too. Compare lesson 3: there, `self.` was
needed so that another method could find a widget. Here it is needed just to
keep something alive.

## 6. `load_image` returns "a picture, or nothing"

```python
def load_image(self, filename: str) -> tk.PhotoImage | None:
```

The `|` reads as "or". The method hands back a picture if the file was
there and `None` if it was not, and `__init__` checks which with
`if self.logo is not None:`. Whenever a hint says `| None`, the caller has a
check to write. (This spelling needs Python 3.10 or newer.)

## Exercises

1. Do the four TRYs in `app.py` and the one in `paths.py`.
2. Add an `icons` folder inside `assets` and give `paths.py` a function
   `icon_path(filename)`.
3. Rewrite `paths.py` with `pathlib`. `tk.PhotoImage` wants a `str`, so the
   function should end with `return str(...)`.
4. Move the whole lesson folder to your Desktop and run it there. Does it
   still find the logo? Why?

## When things go wrong

| What you see | What it means |
|---|---|
| `couldn't open "assets/logo.png": no such file or directory` | A relative path, and the terminal is in a different folder. Build the path from `__file__`. |
| The same error, and the path looks right | Check the spelling, the capital letters and the ending. Windows hides endings by default, so a file may really be `logo.png.png`. |
| `couldn't recognize data in image file` | It is not a PNG or GIF. Renaming a `.jpg` to `.png` does not convert it. |
| No error, and an empty space where the picture should be | The picture was not kept in `self`. |
| `SyntaxError: (unicode error) 'unicodeescape'` | A Windows path in ordinary quotes. `\U` in `C:\Users` is the cause. Use `r"..."`. |

## What is wrong with this version

Everything is stacked in one column down the middle of the window, because
`pack()` is all we know. A real app has a bar across the top, a form with
labels beside their boxes, and a line of status at the bottom. The next
lesson is about arranging things.

Next: [lesson08_frames_grid_pack](../lesson08_frames_grid_pack/).
