# RAG v0 — Example Questions and Answers

This file demonstrates the RAG system's ability to answer questions using retrieved document chunks, provide source citations, and refuse unsupported questions.

## Example 1 — Python Functions

**Question:** What is a Python function?

**Answer:**

A Python function is a reusable block of code that performs a particular task. It helps organize programs, reduce repeated code, and separate responsibilities. Functions are defined using the `def` keyword, can receive input through parameters, and can send a result back through the `return` statement.

**Citations:**
- Source: `python_functions.md`
- Chunk ID: `python_functions.md#0`

## Example 2 — Lists vs Tuples

**Question:** What is the difference between a list and a tuple in Python?

**Answer:**

A list is an ordered and mutable collection where items can be added, removed, or updated, whereas a tuple is an ordered collection that cannot be modified after creation.

**Citations:**
- Source: `python_data_structures.md`
- Chunk ID: `python_data_structures.md#0`

## Example 3 — Exception Handling

**Question:** What is exception handling in Python and why is it used?

**Answer:**

Python uses `try` and `except` blocks to handle exceptions, which are errors that occur during program execution when an operation cannot be completed normally. Programs can also deliberately raise exceptions using the `raise` statement when an input or operation violates a requirement. Exception handling should be specific, and it is used to manage errors such as ValueError, TypeError, NameError, FileNotFoundError, ZeroDivisionError, and KeyError.

**Citations:**
- Source: `python_exceptions.md`
- Chunk ID: `python_exceptions.md#0`
- Source: `python_exceptions.md`
- Chunk ID: `python_exceptions.md#1`

## Example 4 — Virtual Environments

**Question:** What is a Python virtual environment and why should developers use it?

**Answer:**

A virtual environment provides an isolated Python environment for a particular project, ensuring that packages installed inside that environment are separated from packages in other environments. Developers should use virtual environments because different projects can require different versions of the same package, and installing every dependency into one shared environment can cause version conflicts. They improve project isolation and reduce dependency conflicts, especially when working on multiple Python applications.

**Citations:**
- Source: `python_virtual_environments.md`
- Chunk ID: `python_virtual_environments.md#0`
- Source: `python_virtual_environments.md`
- Chunk ID: `python_virtual_environments.md#2`

## Example 5 — Modules vs Packages

**Question:** What is a Python module and how is it different from a package?

**Answer:**

A module is a Python file containing definitions and statements (such as functions, classes, and variables) that allows developers to organize code and reuse functionality. In contrast, a package organizes related modules into a directory structure, which helps developers divide larger applications into logical components.

**Citations:**
- Source: `python_modules_packages.md`
- Chunk ID: `python_modules_packages.md#0`
- Source: `python_modules_packages.md`
- Chunk ID: `python_modules_packages.md#1`

## Example 6 — Unsupported Question (Refusal)

**Question:** Who won the FIFA World Cup in 2022?

**Answer:**

I don't know.

**Citations:**

No citations. The available Python documentation does not contain the requested information.

