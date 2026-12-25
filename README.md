# Library Management System

A Python-based desktop Library Management System developed as an academic project -
**semester 1 jackfruit python project**.

The application provides separate administrator and student/user
workflows for managing books, issuing and returning books, tracking due
dates, and calculating fines. It uses CSV files for storing book and
user records and a wxPython graphical interface.

## Features

### User features

-   Browse and search the available library catalogue.
-   View book availability.
-   Issue books, subject to availability.
-   View issued-book and due-date information.
-   Return books and view applicable fines.

### Administrator features

-   Access the administrator workflow.
-   Manage the library catalogue and book availability.
-   View and manage user/book issue records.
-   Track overdue and lost books.

### Library rules implemented

-   Standard loan period: **15 days**.
-   Late-return fine: **₹10 per day**.
-   Lost-book fine: **₹700**.
-   The application tracks issue, due, and return dates and maintains a
    status for each record.

## Tech Stack

-   **Language:** Python
-   **GUI:** wxPython
-   **Data storage:** CSV files
-   **Python modules:** `csv`, `random`, and `datetime` utilities,
    alongside wxPython

## Project Structure

``` text
Library-Management-System/
├── Library System.py
├── books.csv
├── users.csv
└── README.md
```

-   `Library System.py` --- main application and GUI.
-   `books.csv` --- book catalogue, including genre and total/available
    quantities.
-   `users.csv` --- sample user and book-transaction records used by the
    application.

## Requirements

-   Python 3
-   wxPython

Install wxPython:

``` bash
python -m pip install wxPython
```

> wxPython installation can vary by operating system and Python version.
> Refer to the official wxPython installation instructions if the
> command above does not work in your environment.

## Run the Application

1.  Clone or download this repository.
2.  Open a terminal in the project directory.
3.  Install the required dependency.
4.  Run:

``` bash
python "Library System.py"
```

The application should open its desktop GUI.

## CSV Data

### `books.csv`

The book catalogue contains these fields:

  Column         Description
  -------------- --------------------------------------
  `BOOK TITLE`   Title of the book
  `AUTHOR`       Book author
  `GENRE`        Book category or genre
  `TOTAL`        Total number of copies
  `AVAILABLE`    Number of copies currently available

### `users.csv`

The application uses a CSV file to maintain user and issue/return
information. Its columns include:

-   `SRN`
-   `NAME OF THE BOOK`
-   `NAME OF THE AUTHOR`
-   `DATE OF ISSUE`
-   `DUE DATE`
-   `DATE OF RETURN`
-   `STATUS`
-   `FINE`
-   `FINE STATUS`
-   `PASSWORD`

**Dataset note:** The included `users.csv` contains fictional/demo data,
not real user records.

## Security Note

This project was built as an introductory academic project and is not
production-ready. In particular:

-   Passwords are stored as plain text in the CSV file.
-   The administrator credential is hard-coded in the source.
-   CSV files are used directly as the data store, without a database or
    role-based security layer.

For a real deployment, passwords should be securely hashed,
administrator credentials should be stored outside the source code, and
access to user records should be protected.

## Limitations and Possible Improvements

-   Replace CSV storage with SQLite or another database.
-   Add secure password hashing and configurable administrator accounts.
-   Improve input validation and error handling.
-   Add automated tests for issuing, returning, due-date, and fine
    calculations.
-   Separate GUI, business logic, and data-access code into modules.
-   Add reports and a more modern interface.

## Academic Context

Created as a **Semester 1 Jackfruit Python Project** to practise Python
programming, GUI development, file handling and implementing a basic
real-world management workflow.

------------------------------------------------------------------------
