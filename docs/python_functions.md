# Python Functions

A function is a reusable block of code that performs a particular task. Functions help organize programs, reduce repeated code, and separate responsibilities.

The `def` keyword defines a function. A function can receive input through parameters and send a result back through the `return` statement.

```python
def add(first_number, second_number):
    result = first_number + second_number
    return result

total = add(8, 2)
print(total)
```

In this example, `first_number` and `second_number` are parameters. The values `8` and `2` are arguments supplied when the function is called. The returned result is assigned to `total`.

A function may have default parameter values:

```python
def greet(name="Guest"):
    return f"Hello, {name}"
```

If the caller does not provide an argument for `name`, the default value is used.

Python supports positional and keyword arguments. Keyword arguments identify parameters by name, which can make function calls easier to understand.

If a function reaches its end without executing a `return` statement, it returns `None` automatically. `None` represents the absence of a value.

A docstring is a string placed at the beginning of a function body to describe its purpose. Good function design uses clear names, focused responsibilities, and meaningful return values.

## Source

Official Python 3.13 Tutorial:
https://docs.python.org/3.13/tutorial/controlflow.html#defining-functions
