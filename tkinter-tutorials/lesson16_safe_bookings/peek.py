# peek.py - looks inside the database and prints what is there
#
#     python peek.py            Windows
#     python3 peek.py           Mac and Linux
#
# A .db file is not text. This small program is our window into it.
# It is not part of the app. Run it while the app is open or closed.

import os
import sqlite3

from paths import data_path

db_file = data_path("uba.db")

if not os.path.exists(db_file):
    print("There is no database yet. Run main.py first.")
else:
    connection = sqlite3.connect(db_file)

    tables = connection.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'"
    ).fetchall()

    for table in tables:
        name = table[0]

        # the names of the columns, in order
        columns = []
        for column in connection.execute("PRAGMA table_info(" + name + ")").fetchall():
            columns.append(column[1])

        rows = connection.execute("SELECT * FROM " + name).fetchall()

        print()
        print("TABLE " + name + "   (" + str(len(rows)) + " rows)")
        print("    " + " | ".join(columns))
        for row in rows:
            # NOTICE: None is how Python shows NULL, "no value here"
            pieces = []
            for value in row:
                pieces.append(str(value))
            print("    " + " | ".join(pieces))

    connection.close()
