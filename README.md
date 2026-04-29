# py_Ass7
Assignment7
# Assignment 7 – PostgreSQL with Python

## Overview

This assignment shows how to use Python with PostgreSQL using psycopg2.
Each task is written in a separate file.
For every task, screenshot is shown first and then the code.

---

## Files Included

* task1_db_create.py
* task2_db_delete.py
* task3_connect.py
* task4_create_table.py
* task5_insert_record.py
* task6_fetch_data_from_...py
* task7_delete_record.py
* main.py (not used)

---

## How to Run

1. Make sure PostgreSQL is running
2. Install psycopg2:

```
pip install psycopg2
```

3. Run files one by one in this order:

* task1_db_create.py
* task3_connect.py
* task4_create_table.py
* task5_insert_record.py
* task6_fetch_data_from_...py
* task7_delete_record.py
* task2_db_delete.py (optional)

You can run each file using:

```
python filename.py
```

---

## Description of Tasks

**Task 1 (Create Database):**
Creates a new database in PostgreSQL.

**Task 2 (Delete Database):**
Deletes the database created earlier.

**Task 3 (Connect):**
Connects Python program with PostgreSQL database.

**Task 4 (Create Table):**
Creates a table named employees with Name, ID, and Age.

**Task 5 (Insert Record):**
Takes input from user and inserts data into the table.

**Task 6 (Fetch Data):**
Displays all records from the table using SELECT query.

**Task 7 (Delete Record):**
Deletes a record from the table using ID.

---

## Notes

* %s is used in SQL queries
* commit() is used after insert and delete
* autocommit is used for create/drop database
* connection is closed after use

---

## Conclusion

This assignment helped me understand how to perform basic database operations using Python and PostgreSQL.

---
