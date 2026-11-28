# Lesson 5 - one file becomes three

Run this lesson and the window is the same as lesson 4. This is our second
refactor. The single file is cut into three, and each file is given one job.

| File | Its one job |
|---|---|
| `style.py` | How the app **looks**. The `Style` class. |
| `app.py` | What the app **is and does**. The `App` class. |
| `main.py` | **Starting** it. Four lines. |

## Run it

```
python main.py            Windows
python3 main.py           Mac and Linux
```

You always run `main.py`. The other two files are never run by hand.

## How the split was done

It was cut and paste, and you should try it yourself from a copy of lesson 4:

1. Cut `class Style` out of `main.py` and paste it into a new file, `style.py`.
2. Cut `class App` out and paste it into a new file, `app.py`.
3. Run `main.py`. It fails: `NameError: name 'App' is not defined`.
4. Add `from app import App` to `main.py`. Run it. It fails in a new place:
   `NameError: name 'Style' is not defined`, inside `app.py`.
5. Add `from style import Style` to the top of `app.py`. Run it. It works.

Steps 3 and 4 are not accidents. **Each file only knows the names it defines
itself or imports.** `main.py` could see `App` while they shared a file. Once
they were apart, it had to ask.

## The ideas

**1. A `.py` file is a module, and `import` runs it once.**
When Python reaches `from app import App`, it finds `app.py`, runs the whole
file from top to bottom, and then hands over the name you asked for. That is
why `app.py` must not make the window at the bottom: it would open as soon as
anybody imported the file.

**2. The three ways to write an import.**

| You write | You then use | When |
|---|---|---|
| `import style` | `style.Style.YELLOW` | you want it obvious where every name came from |
| `from style import Style` | `Style.YELLOW` | you want one or two names, and want them short |
| `import tkinter as tk` | `tk.Label` | the module name is long and used a great deal |

They all load the same file. They differ only in what you type afterward.
Avoid `from style import *`. It brings in every name, and nobody reading the
file can tell where a name came from.

**3. Where Python looks.**
For `from app import App`, Python looks for `app.py` in this order:

1. the folder of the file you **ran** (here, this lesson's folder)
2. the modules that came with Python (`os`, `tkinter`, `sqlite3`)
3. the libraries you installed with `pip`

Two things follow. Run `main.py` from its own folder and its neighbours are
always found. And a file of yours called `tkinter.py` is found at step 1,
before the real one at step 2. The last TRY shows you what that looks like.

**4. `if __name__ == "__main__":`**
Every Python file has a variable called `__name__` that Python fills in.

| How the file was started | Its `__name__` |
|---|---|
| You ran it: `python main.py` | `"__main__"` |
| Another file imported it | its file name, such as `"app"` |

So the `if` at the bottom of `main.py` means "only start the app if this file
is the one that was run". Today it makes no difference. It will the first
time somebody imports `main.py` to test something and does not want a window
to open. Write it every time.

**5. Imports point one way.**

```mermaid
flowchart LR
    M["main.py"] --> A["app.py"] --> S["style.py"]
    A --> T["tkinter"]
```

`main.py` imports `app.py`, which imports `style.py`. Nothing points
backward. `style.py` knows nothing about the app that uses it, which is
exactly why any future file can use it too. If you ever find two of your
files importing each other, stop: that is a **circular import**, and we will
meet one, on purpose, in lesson 10.

## Something new in the folder

After the first run you will see a folder called `__pycache__`. Python made
it. It holds a prepared copy of each file that was imported so that the next
start is quicker. You never edit it, you can delete it at any time, and this
repo's `.gitignore` leaves it out.

## Rules of thumb for splitting

- One file, one job. If you cannot say the job in a short sentence, split it.
- File names are lower case with no spaces: `app.py`, not `My App.py`.
- A file with one main class is named after it: `App` lives in `app.py`.
- Never name a file after something you import.

## What is wrong with this version

Open `app.py` and count how many times `bg=Style.BACKGROUND` and
`font=Style.FONT` are typed. The three buttons are nearly the same line three
times. We have put the *values* in one place. We have not yet put the
*repeated work* in one place. That is what methods are for.

Next: [lesson06_methods_self](../lesson06_methods_self/).
