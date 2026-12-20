# Collection Manipulator: Student Data Organizer

A menu-driven Python console application that manages a collection of student records using lists, tuples, sets, and dictionaries.

## Overview

This project demonstrates intermediate Python concepts:

- String formatting (f-strings, `.format()`, `%` formatting)
- Collection data types: List, Tuple, Set, Dictionary
- Mutability and immutability
- Type casting
- The `del` keyword
- Menu-driven program design

## Features

- **Add Student**: stores a new student record (ID, name, age, grade, subjects, date of birth)
- **Display All Students**: shows all records in a formatted output
- **Update Student Information**: modifies details such as age or subjects by student ID
- **Delete Student**: removes a record by student ID using `del`
- **Display Subjects Offered**: lists all unique subjects using a set
- Welcome and exit messages

## Data Structures Used

| Structure | Purpose |
|-----------|---------|
| List | Stores all student records |
| Tuple | Stores each student's unchangeable data (student ID, date of birth) |
| Set | Stores unique subjects, preventing duplicates |
| Dictionary | Stores each student's data with the student ID as key, and name, age, grade, and subjects as values |

## Requirements

- Python 3.8 or higher

No external libraries are required.

## Installation

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

## Usage

```bash
python main.py
```

## Example Output

![Program Output](Output.png)

## Program Flow

1. **Welcome**: displays a greeting and an overview of the program.
2. **Menu**: the user selects an option (Add, Display, Update, Delete, Subjects, Exit).
3. **Data Handling**: inputs are type-cast and stored in the appropriate collections.
4. **Output**: records are displayed using formatted strings.
5. **Exit**: ends the program with a thank-you message.

## Project Structure

```text
.
├── main.py       # Application source code
├── output.png    # Screenshot of program output
└── README.md     # Project documentation
```

## Assumptions

- Student ID is unique and entered as an integer.
- Subjects are entered as a comma-separated string and stored as a set (duplicates removed).
- Date of birth is entered in `YYYY-MM-DD` format.
- Student ID and date of birth are stored in a tuple and are not modified after creation.
- Age is type-cast to an integer.
- Records are stored in memory only and are lost when the program exits.

## Author

**Harshal**
Python – Data Science
