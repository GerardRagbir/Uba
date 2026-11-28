# ============================================================
# STOP 5 of 18 - one file becomes three
# You came from: lesson04_style_class      Next stop: lesson06_methods_self
# ============================================================
# Run with: python main.py     (python3 main.py on Mac and Linux)
# Read in this order: style.py, app.py, then this file.
#
# This is the file you run. It is the front door of the app, and it stays
# this short for the rest of the course. Its only job is to start things.

# NOTICE: app.py is in the same folder as this file, so Python finds it.
# This file does not import tkinter or Style. It never uses them. A file
# imports what it uses itself and nothing more.
from app import App


# NOTICE: this "if" asks one question: "was this file RUN, or was it
# IMPORTED by another file?" When you run a file, Python sets its
# __name__ to "__main__". When a file is imported, its __name__ is its
# file name instead, so the lines below are skipped.
if __name__ == "__main__":
    app = App()
    app.mainloop()

# TRY: add print(__name__) as the first line of this file AND of app.py,
#      then run main.py. Which file printed what?
# TRY: rename style.py to styles.py and run main.py. Read the error from
#      the bottom up. Which file failed, and on which line? Rename it back.
# TRY: make a file called tkinter.py in this folder with one line in it,
#      print("this is MY tkinter"). Run main.py. Then delete your file.
#      Never give a file the name of something you import.
