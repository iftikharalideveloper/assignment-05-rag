# Python Errors and Exception Handling

Errors can occur while writing or running a Python program. A syntax error means the source code does not follow Python's grammar. An exception occurs during program execution when an operation cannot be completed normally.

Examples of common exceptions include:

- `ValueError`: an operation receives a value of an inappropriate kind.
- `TypeError`: an operation or function receives an object of an unsuitable type.
- `NameError`: a name cannot be found.
- `FileNotFoundError`: a requested file does not exist.
- `ZeroDivisionError`: a number is divided by zero.
- `KeyError`: a dictionary key is not present.

Python uses `try` and `except` blocks to handle exceptions.

```python
try:
    number = int("abc")
except ValueError:
    print("Please provide a valid integer.")
```

The code inside `try` is executed first. If a matching exception occurs, Python transfers control to the corresponding `except` block.

An `else` block can run when no exception occurs. A `finally` block runs whether an exception occurred or not, making it useful for cleanup operations.

Programs can raise exceptions deliberately using the `raise` statement when an input or operation violates a requirement.

Exception handling should be specific. Catching every possible exception without a clear reason can hide programming defects and make debugging difficult.

Good error handling explains what went wrong and, when possible, provides a safe way to recover.

## Source

Official Python 3.13 Tutorial:
https://docs.python.org/3.13/tutorial/errors.html
