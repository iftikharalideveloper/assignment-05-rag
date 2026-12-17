# Python Control Flow

Control flow determines which statements execute and how many times they execute. Python provides conditional statements and loops to control program execution.

An `if` statement runs a block when its condition evaluates to true. The `elif` keyword checks another condition, while `else` handles the remaining case.

```python
score = 75

if score >= 80:
    print("Excellent")
elif score >= 50:
    print("Pass")
else:
    print("Fail")
```

A `for` loop iterates over the items of an iterable, such as a list or string.

```python
languages = ["Python", "JavaScript", "Java"]

for language in languages:
    print(language)
```

The `range()` function generates a sequence of integers commonly used in loops. Its stop value is excluded.

```python
for number in range(1, 5):
    print(number)
```

A `while` loop repeats as long as its condition remains true. The loop body should normally update the condition so that the loop eventually stops.

The `break` statement exits the nearest enclosing loop. The `continue` statement skips the rest of the current iteration and proceeds to the next one.

Indentation defines the body of conditional statements and loops. Statements at the same indentation level belong to the same block.

## Source

Official Python 3.13 Tutorial:
https://docs.python.org/3.13/tutorial/controlflow.html
