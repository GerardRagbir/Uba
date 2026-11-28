# ============================================================
# STOP 15 of 18 - the column we missed: changing a table that is in use
# You came from: lesson14_sqlite_crud      Next stop: lesson16_safe_bookings
# ============================================================
# Run with: python main.py     (python3 main.py on Mac and Linux)
# Read in this order: README.md, database.py (upgrade_tables first),
#                     models.py, places.py, validation.py,
#                     pages/customer_page.py.
#
# This file has not changed since lesson 5, apart from this heading.

from app import App


if __name__ == "__main__":
    app = App()
    app.mainloop()
