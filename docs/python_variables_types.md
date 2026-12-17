# Python Variables and Data Types

A variable is a name that refers to an object in a Python program. Assignment creates or updates a name binding. Python programmers do not normally declare a variable's type in advance.

Example:

```python
name = "Ali"
age = 25
height = 5.8
is_learning = True
```

Python determines the type from the assigned object. The examples represent a string, integer, floating-point number, and Boolean value.

Common built-in data types include:

- `int`: whole numbers such as `10` or `-5`.
- `float`: numbers with a fractional component such as `3.14`.
- `str`: text represented by characters.
- `bool`: either `True` or `False`.
- `list`: an ordered, mutable collection.
- `tuple`: an ordered, immutable collection.
- `dict`: a mapping of keys to values.
- `set`: a collection of distinct elements.

The `type()` function can inspect the type of an object.

```python
score = 95
print(type(score))
```

Python is dynamically typed, but it is also strongly typed. Operations between incompatible types may raise errors instead of silently converting every value.

For example, converting text input to an integer may require `int()`:

```python
age_text = "25"
age_number = int(age_text)
```

The `input()` function returns text, even when the user enters digits. Convert the returned string when numerical operations are required.

## Source

Official Python 3.13 Tutorial:
https://docs.python.org/3.13/tutorial/introduction.html
