# Python File Handling and JSON

File handling allows a Python program to read information from files and write information to persistent storage.

The built-in `open()` function opens a file and returns a file object. Common modes include:

- `r`: read an existing file.
- `w`: write to a file, replacing existing content.
- `a`: append content to a file.
- `b`: binary mode.
- `t`: text mode, which is the default.

The `with` statement is recommended for working with files because it ensures that the file is properly closed when the block finishes.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Learning Python")
```

A file can be read using methods such as `read()`, `readline()`, and `readlines()`.

Python's standard library includes the `json` module for working with JSON data. JSON is a common text format for exchanging structured information between applications.

```python
import json

person = {
    "name": "Ali",
    "age": 25
}

with open("person.json", "w", encoding="utf-8") as file:
    json.dump(person, file, indent=2)
```

The `json.dump()` function writes a Python object to a file in JSON format. The `json.load()` function reads JSON from a file and converts it into corresponding Python objects.

Use UTF-8 encoding for predictable text handling. Handle file-related errors because a requested file may not exist or the program may not have permission to access it.

## Source

Official Python 3.13 Tutorial:
https://docs.python.org/3.13/tutorial/inputoutput.html#reading-and-writing-files
