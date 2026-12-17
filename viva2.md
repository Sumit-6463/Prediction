# Python Functions and OOP Viva Preparation

## Part 1: Python Functions --- `*args` and `**kwargs`

### 1. What is a function?

A function is a reusable block of code that performs a specific task. It
can accept input (arguments), process it, and optionally return a
result.

``` python
def greet(name):
    print(f"Hello, {name}")

greet("Rahul")
```

**Output:**

``` text
Hello, Rahul
```

### 2. Parameters vs arguments

-   **Parameter:** The variable written in the function definition.
-   **Argument:** The actual value passed when calling the function.

``` python
def greet(name):  # name is a parameter
    print(name)

greet("Rahul")    # "Rahul" is an argument
```

### 3. Positional and keyword arguments

**Positional arguments** are matched to parameters according to their
position.

``` python
def student(name, age):
    print(name, age)

student("Rahul", 20)
```

**Keyword arguments** are passed using parameter names. Their order does
not have to match the function definition.

``` python
def student(name, age):
    print(name, age)

student(age=20, name="Rahul")
```

### 4. What is `*args`?

`*args` allows a function to accept any number of positional arguments.

-   The values are collected into a **tuple**.
-   The name `args` is a convention; the `*` is what matters.

``` python
def show_numbers(*args):
    print(args)

show_numbers(10, 20, 30)
```

**Output:**

``` text
(10, 20, 30)
```

You can loop through the tuple:

``` python
def add_numbers(*args):
    total = 0
    for number in args:
        total += number
    return total

print(add_numbers(10, 20, 30))
```

**Output:** `60`

### 5. What is `**kwargs`?

`**kwargs` means **keyword arguments**. It allows a function to accept
any number of keyword arguments.

-   The values are collected into a **dictionary**.
-   Each keyword becomes a dictionary key, and its value becomes the
    corresponding dictionary value.
-   `kwargs` is a convention; the `**` is what matters.

``` python
def student_details(**kwargs):
    print(kwargs)

student_details(name="Rahul", age=20, city="Mumbai")
```

**Output:**

``` python
{'name': 'Rahul', 'age': 20, 'city': 'Mumbai'}
```

You can access individual values using dictionary keys:

``` python
def student_details(**kwargs):
    print(kwargs["name"])
    print(kwargs["age"])

student_details(name="Rahul", age=20, city="Mumbai")
```

**Output:**

``` text
Rahul
20
```

You can also loop through the dictionary:

``` python
def display_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

display_details(
    name="Rahul",
    age=20,
    city="Mumbai",
    course="Computer Science"
)
```

**Output:**

``` text
name: Rahul
age: 20
city: Mumbai
course: Computer Science
```

### 6. Difference between `*args` and `**kwargs`

  -----------------------------------------------------------------------
  Feature                 `*args`                 `**kwargs`
  ----------------------- ----------------------- -----------------------
  Accepts                 Multiple positional     Multiple keyword
                          arguments               arguments

  Stored as               Tuple                   Dictionary

  Example call            `demo(10, 20, 30)`      `demo(a=10, b=20)`

  Typical use             When the number of      When the number of
                          positional values is    named values is unknown
                          unknown                 
  -----------------------------------------------------------------------

``` python
def demo(*args):
    print(args)

demo(10, 20, 30)
# (10, 20, 30)


def demo_keywords(**kwargs):
    print(kwargs)

demo_keywords(a=10, b=20)
# {'a': 10, 'b': 20}
```

### 7. Can we use both `*args` and `**kwargs`?

Yes. A function can accept both.

``` python
def example(*args, **kwargs):
    print("Positional:", args)
    print("Keyword:", kwargs)

example(10, 20, name="Rahul", age=20)
```

**Output:**

``` text
Positional: (10, 20)
Keyword: {'name': 'Rahul', 'age': 20}
```

A common parameter order is:

``` python
def function(positional_or_normal_parameters, *args, keyword_only_parameters, **kwargs):
    pass
```

### 8. Important viva questions on functions

**Q1. What is a function?**\
A function is a reusable block of code designed to perform a particular
task.

**Q2. What is the difference between a parameter and an argument?**\
A parameter is a variable in the function definition; an argument is the
actual value passed during a function call.

**Q3. What are keyword arguments?**\
Arguments passed by specifying the parameter names, such as
`student(name="Rahul")`.

**Q4. What is `*args`?**\
It collects a variable number of positional arguments into a tuple.

**Q5. What is `**kwargs`?**\
It collects a variable number of keyword arguments into a dictionary.

**Q6. Why are they called `args` and `kwargs`?**\
They are conventional names. The important syntax is one asterisk (`*`)
or two (`**`); other valid names can be used.

**Q7. What is the difference between `*args` and `**kwargs`?**\
`*args` collects positional arguments in a tuple, while `**kwargs`
collects keyword arguments in a dictionary.

**Q8. Can a function accept any number of arguments?**\
Yes. `*args` supports a variable number of positional arguments, and
`**kwargs` supports a variable number of keyword arguments.

------------------------------------------------------------------------

# Part 2: Object-Oriented Programming (OOP) in Python --- Viva Preparation

## 1. What is OOP?

OOP stands for **Object-Oriented Programming**. It is a programming
paradigm that organizes code around classes and objects. It helps make
programs reusable, structured, and easier to maintain.

## 2. What is a class?

A class is a blueprint or template used to create objects. It defines
the attributes (data) and methods (behaviour) that its objects can have.

``` python
class Student:
    name = "Rahul"
    age = 20
```

## 3. What is an object?

An object is an instance of a class. It can have its own data and can
use the methods defined by its class.

``` python
class Student:
    pass

s1 = Student()
```

Here, `s1` is an object of the `Student` class.

## 4. Difference between a class and an object

  Class                            Object
  -------------------------------- -----------------------------
  Blueprint or template            Instance of a class
  Defines attributes and methods   Uses attributes and methods
  Example: `Student`               Example: `s1 = Student()`

## 5. What are attributes and methods?

-   **Attributes** are variables that store data associated with a class
    or object.
-   **Methods** are functions defined inside a class.

``` python
class Student:
    college = "ABC College"  # Class attribute

    def display(self):       # Method
        print("Student details")
```

## 6. What is `__init__()`?

`__init__()` is a special initializer method that Python calls after
creating a new object. It is commonly used to initialize the object's
attributes. It is often called the constructor in introductory
explanations, although technically `__new__()` creates the object and
`__init__()` initializes it.

``` python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Rahul", 20)
```

## 7. What is `self`?

`self` refers to the current instance of a class. It is used to access
that object's attributes and methods.

``` python
class Student:
    def __init__(self, name):
        self.name = name
```

`self` is not a Python keyword; it is the standard naming convention for
the first parameter of an instance method.

## 8. What are the four pillars of OOP?

The four pillars are:

1.  **Encapsulation**
2.  **Inheritance**
3.  **Polymorphism**
4.  **Abstraction**

### A. Encapsulation

Encapsulation means bundling data and the methods that operate on it
within a class, while controlling how the data is accessed or modified.

``` python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount(5000)
account.deposit(2000)
print(account.get_balance())
```

**Output:** `7000`

In Python:

-   `name` is public by convention.
-   `_name` indicates intended internal use by convention.
-   `__name` triggers name mangling, making direct access less
    straightforward. It does not provide absolute security.

### B. Inheritance

Inheritance allows a child class to acquire and reuse attributes and
methods from a parent class.

``` python
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

d = Dog()
d.eat()
d.bark()
```

**Output:**

``` text
Eating
Barking
```

**Types of inheritance:**

1.  **Single:** One child inherits from one parent.
2.  **Multiple:** One child inherits from more than one parent.
3.  **Multilevel:** A class inherits from a child class, forming a
    chain.
4.  **Hierarchical:** Multiple child classes inherit from one parent.
5.  **Hybrid:** A combination of inheritance structures.

### C. Polymorphism

Polymorphism means "many forms". The same method or interface can
produce different behaviour depending on the object.

``` python
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

animals = [Dog(), Cat()]

for animal in animals:
    animal.sound()
```

**Output:**

``` text
Bark
Meow
```

**Method overriding:** A child class provides its own implementation of
a method inherited from its parent.

``` python
class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

Dog().sound()
```

**Method overloading:** In traditional overloading, multiple methods
have the same name but different parameter lists. Python does not
support this form of method overloading directly. Similar behaviour can
be achieved using default arguments or `*args`.

### D. Abstraction

Abstraction means hiding implementation details and exposing only
essential functionality.

Python supports abstraction using abstract base classes from the `abc`
module.

``` python
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog barks")

dog = Dog()
dog.sound()
```

A class with unimplemented abstract methods cannot normally be
instantiated.

## 9. Difference between encapsulation and abstraction

  -----------------------------------------------------------------------
  Encapsulation                       Abstraction
  ----------------------------------- -----------------------------------
  Bundles data and methods and        Hides implementation details
  controls access                     

  Focuses on organizing and           Focuses on exposing essential
  protecting data                     functionality

  Example: Controlled access to bank  Example: Using an ATM without
  balance                             knowing its internal implementation
  -----------------------------------------------------------------------

## 10. What is `super()`?

`super()` provides access to methods from the next class in the Method
Resolution Order (MRO). It is commonly used to call a parent class's
initializer.

``` python
class Parent:
    def __init__(self, name):
        self.name = name

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

obj = Child("Rahul", 20)
print(obj.name, obj.age)
```

**Output:** `Rahul 20`

## 11. What is method overriding?

Method overriding occurs when a child class provides its own
implementation of a method inherited from its parent class.

## 12. What is method overloading?

Method overloading traditionally means defining multiple methods with
the same name but different parameter lists. Python does not directly
support traditional method overloading. Default parameters and `*args`
can be used for similar flexibility.

## 13. What is the difference between `self` and `super()`?

-   `self` refers to the current object.
-   `super()` provides access to the next class in the MRO, often used
    to call parent-class methods.

## 14. What are instance variables and class variables?

**Instance variables** belong to individual objects. Each object can
have different values.

**Class variables** are defined in the class body and are shared by
instances unless an instance attribute with the same name overrides
them.

``` python
class Student:
    college = "ABC College"  # Class variable

    def __init__(self, name, age):
        self.name = name     # Instance variable
        self.age = age       # Instance variable

s1 = Student("Rahul", 20)
s2 = Student("Priya", 21)

print(s1.name)
print(s2.name)
print(s1.college)
print(s2.college)
```

## 15. What are the three types of methods in Python classes?

**Instance method:** Works with an individual object and takes `self` as
its first parameter.

``` python
class Student:
    def display(self):
        print("Student details")
```

**Class method:** Works with the class and takes `cls` as its first
parameter. It uses `@classmethod`.

``` python
class Student:
    college = "ABC"

    @classmethod
    def change_college(cls, name):
        cls.college = name
```

**Static method:** Does not automatically receive `self` or `cls`. It
uses `@staticmethod`.

``` python
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b
```

  Method            First parameter      Decorator
  ----------------- -------------------- -----------------
  Instance method   `self`               None
  Class method      `cls`                `@classmethod`
  Static method     None automatically   `@staticmethod`

## 16. What is composition?

Composition means building a class using objects of other classes. It
represents a **has-a** relationship.

For example, a car has an engine.

``` python
class Engine:
    def start(self):
        print("Engine started")

class Car:
    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        self.engine.start()
        print("Car started")

car = Car()
car.start_car()
```

**Difference:** - Inheritance: A car **is a** vehicle. - Composition: A
car **has an** engine.

------------------------------------------------------------------------

# Part 3: Python-Specific OOP Viva Questions

  -----------------------------------------------------------------------
  Question                            Answer
  ----------------------------------- -----------------------------------
  Is Python object-oriented?          Yes. Python supports OOP and other
                                      programming paradigms.

  Is Python purely object-oriented?   No. Python is a multi-paradigm
                                      language.

  What is `__new__()`?                A special method responsible for
                                      creating an instance.

  What is `__init__()`?               A special method used to initialize
                                      an instance.

  What is `__str__()`?                Defines a readable string
                                      representation of an object.

  What is `__del__()`?                A finalizer that may run when an
                                      object is being finalized; its
                                      timing is not guaranteed.

  What does `type()` do?              Returns the type or class of an
                                      object.

  What does `isinstance()` do?        Checks whether an object is an
                                      instance of a class or its
                                      subclass.

  What does `issubclass()` do?        Checks whether one class is a
                                      subclass of another.

  What is `__dict__`?                 An attribute dictionary available
                                      on many objects and classes.

  What is MRO?                        Method Resolution Order: the order
                                      Python follows to look up methods
                                      in inheritance.

  What is multiple inheritance?       A class inheriting from more than
                                      one parent class.
  -----------------------------------------------------------------------

## Part 4: Important Differences for Viva

  -----------------------------------------------------------------------
  Concept                             Difference
  ----------------------------------- -----------------------------------
  Class vs Object                     Blueprint vs instance

  `__new__()` vs `__init__()`         Creates an object vs initializes it

  `self` vs `super()`                 Current instance vs access through
                                      the MRO

  Overloading vs Overriding           Same-name operations with different
                                      parameters vs redefining an
                                      inherited method

  Class vs Instance variable          Shared class-level attribute vs
                                      per-object attribute

  Inheritance vs Composition          Is-a relationship vs has-a
                                      relationship

  Abstraction vs Encapsulation        Hiding implementation vs bundling
                                      data and controlling access
  -----------------------------------------------------------------------

------------------------------------------------------------------------

# Part 5: Output-Based Viva Practice

Try predicting the output before running each program.

### Question 1: Objects and instance variables

``` python
class Student:
    def __init__(self, name):
        self.name = name

s1 = Student("Rahul")
s2 = Student("Priya")

print(s1.name)
print(s2.name)
```

**Answer:**

``` text
Rahul
Priya
```

### Question 2: Inheritance

``` python
class A:
    def show(self):
        print("Class A")

class B(A):
    pass

obj = B()
obj.show()
```

**Answer:**

``` text
Class A
```

Class B inherits the `show()` method from class A.

### Question 3: Class and instance variables

``` python
class Student:
    college = "ABC"

s1 = Student()
s2 = Student()

s1.college = "XYZ"

print(s1.college)
print(s2.college)
```

**Answer:**

``` text
XYZ
ABC
```

Assigning `s1.college` creates an instance attribute that shadows the
class variable. It does not change the class variable itself.

### Question 4: `super()`

``` python
class Parent:
    def show(self):
        print("Parent")

class Child(Parent):
    def show(self):
        super().show()
        print("Child")

obj = Child()
obj.show()
```

**Answer:**

``` text
Parent
Child
```

------------------------------------------------------------------------

# Part 6: Last-Minute Viva Revision

Learn these short definitions for quick recall:

1.  **OOP:** Programming based on classes and objects.
2.  **Class:** Blueprint for creating objects.
3.  **Object:** Instance of a class.
4.  **Method:** Function defined inside a class.
5.  **Attribute:** Variable associated with a class or object.
6.  **Constructor (informal term):** Initializer called during object
    initialization.
7.  **Self:** Reference to the current instance.
8.  **Encapsulation:** Bundling data and methods and controlling access.
9.  **Inheritance:** Acquiring functionality from another class.
10. **Polymorphism:** Same interface, different behaviours.
11. **Abstraction:** Hiding implementation details.
12. **Overriding:** Redefining an inherited method in a child class.
13. **Overloading:** Same method name with different parameter lists;
    not directly supported in the traditional way by Python.
14. **Super:** Accesses the next class in the MRO.
15. **Composition:** Creating a class using objects of other classes.
16. **MRO:** Order in which Python searches for methods in inheritance.
17. **Class variable:** Attribute shared at the class level.
18. **Instance variable:** Attribute belonging to an individual object.

## Final Viva Tips

-   Give a definition first, then one simple example.
-   Be prepared to write a small program for each of the four pillars.
-   Understand `self`, `__init__()`, `super()`, `*args`, and `**kwargs`
    particularly well.
-   If you do not know an answer, explain the related concept you do
    understand instead of guessing.
-   Practise explaining code line by line.
