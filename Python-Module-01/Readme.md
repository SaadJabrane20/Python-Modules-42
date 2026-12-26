# Python Module 01 — Object-Oriented Programming

## Overview

This module introduces **Object-Oriented Programming (OOP)** in Python, a programming paradigm that organizes code around objects containing data (attributes) and behavior (methods).

It explores how to create objects, manage their state, reuse code through inheritance, and structure relationships between classes.

## Core Concepts

### 1. Classes and Objects
- **Class:** A blueprint that defines an object's attributes and methods.
- **Object (Instance):** A specific instance created from a class, with its own state.

### 2. Constructors and Initialization
- `__init__()`: Initializes an object's attributes when an instance is created.
- `self`: A reference to the current instance, allowing methods to access its attributes and other methods.

### 3. Attributes
- **Instance Attributes:** Variables belonging to a specific object.
- **Class Attributes:** Variables shared by all instances of a class.
- **Encapsulation:** Organizing data and controlling how it is accessed or modified.

### 4. Methods
- **Instance Methods:** Operate on an instance and receive `self`.
- **Class Methods (`@classmethod`):** Operate on the class and receive `cls`.
- **Static Methods (`@staticmethod`):** Belong to a class logically but don't receive `self` or `cls`.

### 5. Inheritance
Allows a class to inherit attributes and methods from another class, promoting code reuse and specialization.

- **Parent Class:** The class being inherited from.
- **Child Class:** The class that inherits from another class.
- `super()`: Provides access to parent-class functionality.
- **Method Overriding:** Allows a child class to provide its own implementation of an inherited method.

### 6. Object Relationships
- **Composition:** Building a class using instances of other classes as components.
- **Nested Classes:** Defining a class inside another class to logically group related functionality.

### 7. Object State and Behavior
An object's state is represented by its attributes, while its behavior is defined by its methods. Method calls can modify the object's state and produce different results over its lifetime.

## Key Python Syntax

| Syntax | Purpose |
|---|---|
| `class MyClass:` | Define a class |
| `def __init__(self):` | Initialize an instance |
| `self.attribute` | Access an instance attribute |
| `@classmethod` | Define a class method |
| `@staticmethod` | Define a static method |
| `super()` | Access parent-class functionality |
| `class Child(Parent):` | Implement inheritance |
| `@property` | Define a managed attribute |
| `@attribute.setter` | Define attribute modification behavior |

---

**Language:** Python 3
**Module:** 01
**Main Topic:** Object-Oriented Programming
