# Python Data Structures

Data structures organize multiple values so that a program can store, access, and process information efficiently. Python provides built-in collection types including lists, tuples, sets, and dictionaries.

A list is an ordered and mutable collection. Items can be added, removed, or updated.

```python
languages = ["Python", "JavaScript"]
languages.append("Java")
print(languages[0])
```

List indexing starts at zero. The first item is at index `0`, and negative indexes can access items from the end.

A tuple is an ordered collection that cannot be modified after creation. Tuples are useful when a group of values should remain unchanged.

```python
coordinates = (10, 20)
```

A set stores distinct elements. Duplicate values are removed, and sets support operations such as union, intersection, and difference.

```python
unique_numbers = {1, 2, 2, 3}
```

A dictionary stores key-value pairs. Keys are used to retrieve associated values.

```python
person = {
    "name": "Ali",
    "age": 25
}

print(person["name"])
```

Use a list when order and modification are important. Use a tuple for a fixed collection, a set for uniqueness and membership operations, and a dictionary when values need to be accessed through meaningful keys.

Choosing the right data structure makes code easier to understand and can improve performance.


## Source

Official Python 3.13 Tutorial:
https://docs.python.org/3.13/tutorial/datastructures.html

