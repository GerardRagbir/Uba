# widgets.py - small functions that make our widgets look the same everywhere
#
# These were methods of App in lesson 8. Look back at them: not one of them
# ever used self. A method that never uses self does not need to be a
# method. So they are plain functions now, in a file of their own, and any
# page can import them.
#
# Each one MAKES a widget and returns it. None of them places it. The
# caller does that, with pack or grid.

import tkinter as tk

from style import Style


def make_card(parent) -> tk.Frame:
    # a white box with space inside its edge, for a form to sit in
    return tk.Frame(parent, bg=Style.PANEL, padx=30, pady=25)


def make_label(parent, text: str, colour: str = Style.TEXT, font: tuple = Style.FONT) -> tk.Label:
    # a label takes the background colour of whatever it sits in
    return tk.Label(parent, text=text, font=font, bg=parent.cget("bg"), fg=colour)


def make_entry(parent, hide: bool = False) -> tk.Entry:
    entry = tk.Entry(parent, font=Style.FONT, width=22, bg=Style.PANEL, fg=Style.TEXT,
                     insertbackground=Style.TEXT)
    if hide:
        # show a star for each character typed. For passwords.
        entry.config(show="*")
    return entry


def make_button(parent, text: str, command, main: bool = False) -> tk.Button:
    # highlightbackground only matters on a Mac: the colour around a button
    button = tk.Button(parent, text=text, font=Style.FONT, command=command,
                       highlightbackground=parent.cget("bg"))
    if main:
        # the one important button on a page is yellow and bold
        button.config(bg=Style.YELLOW, fg=Style.TEXT, font=Style.FONT_BOLD)
    return button
