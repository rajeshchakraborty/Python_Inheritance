# Inheritance in Python (OOP Examples)

This project demonstrates different types of **inheritance in Python** using simple, real-world examples based on mobile phones. It helps understand how classes share attributes and methods in Object-Oriented Programming (OOP).

---

## Types of Inheritance Covered

### 1. Multilevel Inheritance
A class inherits from another class, which itself inherits from another class.

Example:
- `Phone` → Parent class  
- `SmartPhone` → Child class inheriting from `Phone`

The child class can access and extend the behavior of the parent class using `super()`.

---

### 2. Hierarchical Inheritance
Multiple child classes inherit from a single parent class.

Example:
- `Phone` → Parent class  
- `SmartPhone` and `FeaturePhone` → Child classes

Both child classes share common functionality from the `Phone` class.

---

### 3. Multiple Inheritance
A class inherits from more than one parent class.

Example:
- `Product` inherits from both `Phone` and `SmartPhone`

This allows the child class to combine features from multiple classes.

---

## Concepts Demonstrated

- Class and Object
- Inheritance
- Method Overriding
- Use of `super()`
- Multiple Parent Classes

---

## How to Run

1. Save the code in a `.py` file
2. Run the file using Python:
   ```bash
   python filename.py
