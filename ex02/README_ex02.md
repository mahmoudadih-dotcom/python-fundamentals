# ex02 – Validate a Dictionary

A beginner Python project that collects user information and checks whether the data is valid using a validation function.

## Project Goal

Practice working with Python dictionaries, functions, conditions, data types, and return values.

## Features

- Collects a user's name, age, and email using `input()`.
- Converts the age to an integer and handles invalid number input with `try/except`.
- Uses a `validate(data)` function to check the dictionary.
- Checks that the required keys (`name`, `age`, and `email`) exist.
- Checks the data types and rejects empty names or emails.
- Checks that the age is greater than zero.
- Performs a basic email check by looking for `@`.
- Returns `True` when the data passes the checks, otherwise returns `False`.
- Uses `if/else` to display the validation result.

## Concepts Practiced

- Dictionaries
- Functions and parameters
- `return`
- `if/else` conditions
- `isinstance()`
- String methods such as `.strip()`
- `try/except`
- Boolean values (`True` and `False`)

## How to Run

Make sure Python 3 is installed, then run:

```bash
python3 ex02.py
```

Follow the prompts and enter your name, age, and email.

## Example Output

```text
Enter your name: Mahmoud
Enter your age: 18
Enter your email: mahmoud@example.com
Valid user!
```

The email check in this project is intentionally basic. It checks for the presence of `@`; it is not a complete email-address verification system.

## What I Learned

This project helped me understand how to pass a dictionary to a function, validate its values, and use the function's Boolean return value in an `if/else` statement.
