# peek.py - looks inside the database and prints what is there
#
#     python peek.py            Windows
#     python3 peek.py           Mac and Linux
#
# A .db file is not text. Open data/uba.db in your editor and you will
# see nonsense. This small program is our window into it.
# It is not part of the app.

import os
import sqlite3

from paths import data_path

db_file = data_path("uba.db")

if not os.path.exists(db_file):
    print("There is no database yet. Run database.py first.")
else:
    connection = sqlite3.connect(db_file)

    # NOTICE: the database keeps a list of its own tables, in a table
    # called sqlite_master. SELECT is the SQL for reading, and you will
    # use it properly in lesson 14. fetchall gives the rows as a list.
    tables = connection.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'"
    ).fetchall()

    for table in tables:
        name = table[0]
        count = connection.execute("SELECT COUNT(*) FROM " + name).fetchone()[0]
        print()
        print("TABLE " + name + "   (" + str(count) + " rows)")

        # PRAGMA table_info gives one row for each COLUMN of a table:
        # (position, name, type, not null?, default, primary key?)
        for column in connection.execute("PRAGMA table_info(" + name + ")").fetchall():
            line = "    " + column[1].ljust(14) + column[2].ljust(9)
            if column[5]:
                line = line + " PRIMARY KEY"
            if column[3]:
                line = line + " NOT NULL"
            if column[4] is not None:
                line = line + " DEFAULT " + str(column[4])
            print(line)

    connection.close()
