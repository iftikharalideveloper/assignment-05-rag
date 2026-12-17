# Python Object-Oriented Programming

Object-oriented programming (OOP) is a way to organize software around objects. An object combines data and behavior. In Python, a class defines the structure and behavior that its instances can have.

A class is created using the `class` keyword. The `__init__` method is commonly used to initialize instance attributes when a new object is created.

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"My name is {self.name}"

student = Student("Ali", 22)
print(student.introduce())
```

Here, `Student` is the class and `student` is an instance. The `self` parameter refers to the current instance and allows methods to access its attributes.

An instance attribute belongs to an individual object. A class attribute is defined on the class and can be shared through the class or its instances.

Inheritance allows a new class to reuse and extend behavior from an existing class.

```python
class Developer(Student):
    def write_code(self):
        return "Writing software"
```

The `Developer` class inherits from `Student` and adds its own method.

OOP can help model entities and separate responsibilities in larger programs. Classes should represent meaningful concepts rather than being introduced unnecessarily for every small task.

## Source

Official Python 3.13 Tutorial:
https://docs.python.org/3.13/tutorial/classes.html
