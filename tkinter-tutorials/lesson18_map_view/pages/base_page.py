# pages/base_page.py - what every page has in common
#
# In lesson 10 the three pages each began with the same lines: make a
# frame, keep the app, make a card. Each had its own show_problem. Each
# counted its own grid rows by hand. That is all written here now, ONCE,
# and every page inherits it:
#
#                         BasePage
#        /       |        |        |        |        \
#    LoginPage  RegisterPage  AccountPage  CustomerMenu  DriverMenu  ...
#
# It is the same move as User and Customer in models.py.

import tkinter as tk
from tkinter import ttk

from style import Style
from widgets import make_button, make_card, make_entry, make_label


class BasePage(tk.Frame):

    def __init__(self, parent, app):
        super().__init__(parent, bg=Style.BACKGROUND)
        self.app = app

        # every page is a white card on the background
        self.card = make_card(self)
        self.card.pack(pady=25)

        # NOTICE: the page counts its own rows. Each add_ method below puts
        # its widget in row self.row and then adds 1. Nobody types a row
        # number again, and adding a line in the middle of a form no
        # longer means renumbering everything under it.
        self.row = 0

        # the label that show_problem and show_done write in.
        # None until add_message() makes it.
        self.message = None

        # NOTICE: the parent's __init__ calls build(), and each CHILD
        # writes its own build(). So the parent decides WHEN the page is
        # built, and the child decides WHAT is on it. A child page never
        # needs an __init__ of its own.
        self.build()

    def build(self) -> None:
        # each page replaces this with its own
        pass

    # ---------- adding things to the card, one row at a time ----------

    def add_heading(self, text: str) -> tk.Label:
        label = make_label(self.card, text, font=Style.FONT_HEADING)
        label.grid(row=self.row, column=0, columnspan=2, pady=(0, 10))
        self.row = self.row + 1
        return label

    def add_text(self, text: str, colour: str = Style.MUTED) -> tk.Label:
        label = make_label(self.card, text, colour=colour)
        label.config(wraplength=420)
        label.grid(row=self.row, column=0, columnspan=2, pady=(0, 10))
        self.row = self.row + 1
        return label

    def add_field(self, label: str, hide: bool = False) -> tk.Entry:
        # one row of a form: a label on the left and a text box on the
        # right. Gives back the BOX, to be read later.
        make_label(self.card, label).grid(row=self.row, column=0, sticky="e", padx=5, pady=5)
        box = make_entry(self.card, hide)
        box.grid(row=self.row, column=1, padx=5, pady=5)
        self.row = self.row + 1
        return box

    def add_choice(self, label: str, choices: list, command=None) -> tk.StringVar:
        # one row of a form: a label and a set of round "radio" buttons,
        # of which only one can be chosen.
        # NOTICE: a StringVar is a box that holds one piece of text and
        # that widgets can share. All the radio buttons are given the SAME
        # one. Clicking a button puts that button's value into it, and
        # we read the choice later with .get().
        chosen = tk.StringVar(value=choices[0])

        make_label(self.card, label).grid(row=self.row, column=0, sticky="e", padx=5, pady=5)
        holder = tk.Frame(self.card, bg=Style.PANEL)
        holder.grid(row=self.row, column=1, sticky="w", padx=5, pady=5)
        for choice in choices:
            tk.Radiobutton(holder, text=choice.capitalize(), value=choice, variable=chosen,
                           command=command, font=Style.FONT, bg=Style.PANEL, fg=Style.TEXT,
                           activebackground=Style.PANEL, selectcolor=Style.PANEL).pack(side="left")
        self.row = self.row + 1
        return chosen

    def add_dropdown(self, label: str, choices: list) -> ttk.Combobox:
        # one row of a form: a label and a dropdown list.
        # NOTICE: Combobox comes from ttk, a second set of widgets inside
        # tkinter. state="readonly" means the user can only pick from the
        # list and cannot type something of their own. A choice the user
        # cannot get wrong needs no validation.
        make_label(self.card, label).grid(row=self.row, column=0, sticky="e", padx=5, pady=5)
        box = ttk.Combobox(self.card, values=choices, state="readonly", font=Style.FONT, width=20)
        box.grid(row=self.row, column=1, padx=5, pady=5)
        self.row = self.row + 1
        return box

    def add_button(self, text: str, command, main: bool = False) -> tk.Button:
        button = make_button(self.card, text, command, main)
        button.config(width=30)
        button.grid(row=self.row, column=0, columnspan=2, sticky="ew", pady=3)
        self.row = self.row + 1
        return button

    def add_list(self, lines: list, height: int = 8) -> tk.Listbox:
        # a Listbox shows a list of lines and lets the user click one
        box = tk.Listbox(self.card, width=70, height=height, font=Style.FONT_SMALL,
                         bg=Style.PANEL, fg=Style.TEXT, selectbackground=Style.YELLOW,
                         selectforeground=Style.TEXT, exportselection=False)
        for line in lines:
            box.insert("end", line)         # "end" means after the last row
        box.grid(row=self.row, column=0, columnspan=2, pady=5)
        self.row = self.row + 1
        return box

    def chosen_row(self, box: tk.Listbox) -> int:
        # which row of a list is clicked: 0 for the first, or -1 for none.
        # NOTICE: always check for -1. In Python, item -1 of a list is the
        # LAST item, so a forgotten check quietly acts on the wrong row.
        selection = box.curselection()
        if len(selection) == 0:
            return -1
        return selection[0]

    # ---------- messages ----------

    def add_message(self) -> None:
        # the place in the form where problems and successes are shown
        self.message = make_label(self.card, "", font=Style.FONT_SMALL)
        self.message.config(wraplength=420)
        self.message.grid(row=self.row, column=0, columnspan=2, pady=5)
        self.row = self.row + 1

    # NOTICE: "box: tk.Entry | None = None". The box is optional. Give one
    # and the typing cursor moves to it. Leave it out and nothing moves.
    def show_problem(self, text: str, box: tk.Entry | None = None) -> None:
        self.message.config(text=text, fg=Style.ERROR)
        if box is not None:
            box.focus()

    def show_done(self, text: str) -> None:
        self.message.config(text=text, fg=Style.SUCCESS)
