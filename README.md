# Hospital_Management_System

A hospital database schema plus a Tkinter desktop front end that runs queries against it.

## Database

`sqlquery.sql` creates the `sqlquery` database and five tables:

| Table | Holds |
| --- | --- |
| `DOCTOR` | id, name, email, salary, mobile, sex, age, experience, specialization |
| `staff` | same fields minus specialization |
| `patient` | id, name, email, mobile, sex, age, medical history |
| `Children_of_DOCTOR` | children of a doctor, keyed to `Doctor_id` |
| `Children_of_staff` | children of a staff member, keyed to `staff_id` |

Emails are unique and not null, and the two children tables carry foreign keys to their parents.

## Desktop app

`test_sql.py` is a Tkinter window over `mysql.connector`. `get_data(query)` opens a connection, runs a query and returns the rows; `display_data(query, title)` shows them in a scrollable window; `insert_data(table, data)` writes a row. The connection block points at `localhost`, user `root`, database `sqlquery`.

## Run it

1. Load the schema: `mysql -u root -p < sqlquery.sql`
2. Set the password in the connection block of `test_sql.py` to your own.
3. `python test_sql.py` (needs `mysql-connector-python` and a Tkinter build of Python).

`test_sql.ipynb` is the same work in notebook form, and `Copy of test_sql.py` is a duplicate of the script.

---

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
