# ============================================================
# STOP 1 of 18 - the scaffold
# Read README.md first.          Next stop: lesson02_class
# ============================================================
# Run with: python main.py     (python3 main.py on Mac and Linux)
#
# A scaffold is the frame you put up before you build anything. This file
# is the smallest tkinter program there is: an empty window that stays
# open. Every lesson after this one hangs something on it.

# tkinter comes with Python. "as tk" lets us write tk. instead of tkinter.
import tkinter as tk

# 1. make the window
# NOTICE: tk.Tk() makes the ONE main window of the program. A program has
# exactly one of these, however many screens it seems to have later.
window = tk.Tk()

# 2. describe it
window.title("UBA Taxi Booking")    # the words in the bar at the top
window.geometry("520x680")          # width x height, in pixels, as TEXT

# 3. show it, and wait
# NOTICE: the program stops on this line and waits for the user to do
# something. It only moves past it when the window is closed. So this is
# always the last line that matters.
window.mainloop()

print("The window was closed, so the program carried on to here.")

# TRY: change the title and the size, and run it again.
# TRY: delete the line window.mainloop() and run it. What did you see?
# TRY: move the print line to just above window.mainloop(). When does the
#      message appear now, and why?
# TRY: add window.resizable(False, False) above mainloop and try to drag
#      the corner of the window.
