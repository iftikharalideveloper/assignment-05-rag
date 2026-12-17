# Python Modules and Packages

A module is a Python file containing definitions and statements. Modules allow developers to organize code into separate files and reuse functionality across programs.

A module can define functions, classes, and variables. Another Python file can access these definitions through an `import` statement.

Example:

```python
import math

result = math.sqrt(25)
print(result)
```

The `math` module is part of Python's standard library. It provides mathematical functions and constants.

A program can import a specific name from a module:

```python
from math import pi

print(pi)
```

An alias gives an imported module or name a shorter local name:

```python
import math as m

print(m.sqrt(16))
```

A package organizes related modules into a directory structure. Packages help developers divide larger applications into logical components.

For example:

```text
my_project/
    main.py
    utilities/
        __init__.py
        calculations.py
        formatting.py
```

The modules inside a package can be imported using package paths, such as `from utilities import calculations`.

Python searches for modules using its module search path. A module must be available in an appropriate location for an import to succeed.

The `if __name__ == "__main__":` pattern allows a Python file to behave differently when executed directly compared with when it is imported by another module.

## Source

Official Python 3.13 Tutorial:
https://docs.python.org/3.13/tutorial/modules.html
