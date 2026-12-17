# Python Programming – Practical-wise Viva Questions & Answers

Short answers, simple examples, and code explanations for quick viva revision.

> **Note:** Practicals 7 and 9 are covered here as File Handling and Tkinter, respectively. The Tkinter section is intentionally more detailed because it is an important topic.

---

## Practical 1 – Basic Python Programs

### Python basics

**1. What is Python?**  
Python is a high-level, interpreted, general-purpose programming language.

**2. Who developed Python?**  
Guido van Rossum.

**3. What is an IDE?**  
An Integrated Development Environment is software used to write, run, and debug programs. Examples: PyCharm and VS Code.

**4. What is a variable?**  
A variable is a name used to store or refer to a value.

**5. Does Python require variable declaration?**  
No. A variable is created when a value is assigned to it.

**6. What is dynamic typing?**  
Python determines a variable's type automatically at runtime.

**7. What is indentation?**  
Spaces at the beginning of a line used to define a block of code. Python commonly uses four spaces.

**8. How do you write a single-line comment?**  
Using `#`.

**9. What is type casting?**  
Converting one data type into another, such as `int("5")` or `str(10)`.

**10. What are common Python data types?**  
`int`, `float`, `str`, `bool`, `list`, `tuple`, `set`, and `dict`.

**11. What is the difference between `=` and `==`?**  
`=` assigns a value; `==` compares two values.

### Program-related questions

**12. What is the difference between `/` and `//`?**  
`/` performs normal division; `//` performs floor division.

**13. What does `%` do?**  
It returns the remainder. Example: `10 % 3` gives `1`.

**14. What does `**` do?**  
It performs exponentiation. Example: `2 ** 3` gives `8`.

**15. What is swapping?**  
Exchanging the values of two variables. Example: `a, b = b, a`.

**16. What is a quadratic equation?**  
An equation of the form `ax² + bx + c = 0`.

**17. What is the discriminant?**  
`b² - 4ac`. It helps determine the nature of the roots.

**18. What are bitwise operators?**  
Operators that work on the binary bits of integers: `&`, `|`, `^`, `~`, `<<`, `>>`.

**19. What is compound interest?**  
Interest calculated on the principal and previously accumulated interest. Formula: `CI = P(1 + R/100)^T - P`.

**20. What does `random.randint(0, 100)` do?**  
It returns a random integer from 0 to 100, including both limits.

**21. Which module is used to display a calendar?**  
The `calendar` module. Example: `calendar.month(2019, 1)` displays January 2019.

**22. What is a binary number?**  
A number represented using only `0` and `1`.

**23. What does `bin()` do?**  
It converts an integer to a binary string, such as `bin(5)` → `'0b101'`.

---

## Practical 2 – Conditionals and Loops

### Conditional statements and loops

**1. What is a conditional statement?**  
It executes statements depending on whether a condition is true or false.

**2. Which keywords are used for decision-making?**  
`if`, `elif`, and `else`.

**3. What is a loop?**  
A loop repeats a block of statements.

**4. What are the main loops in Python?**  
`for` and `while`.

**5. Difference between `for` and `while`?**  
A `for` loop iterates over a sequence or range; a `while` loop repeats while its condition is true.

**6. What is a nested loop?**  
A loop inside another loop.

**7. Difference between `break`, `continue`, and `pass`?**  
`break` stops the loop; `continue` skips the current iteration; `pass` does nothing and acts as a placeholder.

### Questions from the programs

**8. What is a prime number?**  
A number greater than 1 with exactly two positive factors: 1 and itself. Example: 7.

**9. Is 1 a prime number?**  
No. It has only one positive factor.

**10. Why check divisors only up to the square root in a prime check?**  
If a number has a factor larger than its square root, it must also have a matching factor smaller than the square root.

**11. What is an Armstrong number?**  
A number equal to the sum of its digits raised to the power of the number of digits. Example: `153 = 1³ + 5³ + 3³`.

**12. What is a palindrome number?**  
A number that reads the same forward and backward. Example: 121.

**13. How do you get the last digit of a number?**  
Using `% 10`.

**14. How do you remove the last digit?**  
Using `// 10`.

**15. How do you check whether a character is a vowel?**  
Check whether its lowercase form is present in `"aeiou"`.

**16. What is a matrix?**  
A rectangular arrangement of elements in rows and columns.

**17. How are two matrices added?**  
By adding corresponding elements. They must have the same dimensions.

**18. What is password validation?**  
Checking whether a password satisfies rules such as length, uppercase, lowercase, digit, and special character requirements.

**19. What is a leap year?**  
A year with 366 days. A leap year is divisible by 4, except century years must also be divisible by 400.

---

## Practical 3 – Lists, Strings, Dictionaries, Sets, and Tuples

### Lists

**1. What is a list?**  
An ordered and mutable collection. Example: `[10, 20, 30]`.

**2. How are lists created?**  
Using square brackets `[]`.

**3. What is indexing?**  
Accessing an element by its position. Python indexing starts from 0.

**4. What is negative indexing?**  
Accessing elements from the end. `-1` means the last element.

**5. What is slicing?**  
Extracting a part of a sequence. Example: `a[1:3]`.

**6. What does `append()` do?**  
Adds one element at the end of a list.

**7. Difference between `append()` and `extend()`?**  
`append()` adds its argument as one item; `extend()` adds each element from an iterable.

**8. Difference between `remove()` and `pop()`?**  
`remove(value)` removes a matching value; `pop(index)` removes and returns an item by index. Without an index, `pop()` removes the last item.

**9. What is Bubble Sort?**  
A sorting algorithm that repeatedly compares adjacent elements and swaps them when they are in the wrong order.

**10. What is the time complexity of Bubble Sort?**  
Average and worst case: `O(n²)`. Optimized best case: `O(n)`.

### Strings

**11. What is a string?**  
A sequence of characters written inside quotes.

**12. Are strings mutable?**  
No. Strings are immutable.

**13. What does `lower()` do?**  
Converts alphabetic characters to lowercase.

**14. What does `isupper()` do?**  
Checks whether all cased characters in a string are uppercase.

**15. What does `islower()` do?**  
Checks whether all cased characters in a string are lowercase.

**16. What does `isdigit()` do?**  
Checks whether all characters in a string are digits.

**17. What does `split()` do?**  
Splits a string into a list. Example: `"hi there".split()` → `['hi', 'there']`.

### Dictionaries

**18. What is a dictionary?**  
A mutable collection of key-value pairs. Example: `{"name": "Raju", "age": 20}`.

**19. How is a dictionary created?**  
Using curly brackets `{}` with key-value pairs.

**20. Can dictionary keys be duplicated?**  
No. Keys are unique. Assigning an existing key updates its value.

**21. Can dictionary values be duplicated?**  
Yes.

**22. What do `keys()`, `values()`, and `items()` return?**  
They return the dictionary's keys, values, and key-value pairs respectively.

**23. What does `get()` do?**  
Returns the value for a key; it can return a default if the key is missing. Example: `d.get("age", 0)`.

**24. What does `update()` do?**  
Adds new key-value pairs or updates existing ones.

**25. What is a nested dictionary?**  
A dictionary inside another dictionary. It is useful for storing structured records such as student details.

### Sets

**26. What is a set?**  
An unordered collection of unique elements.

**27. Can a set contain duplicate elements?**  
No. Duplicate values are removed automatically.

**28. How do you create an empty set?**  
Using `set()`. `{}` creates an empty dictionary.

**29. What are the main set operations?**  
Union `|`, intersection `&`, difference `-`, and symmetric difference `^`.

**30. Difference between `remove()` and `discard()` in a set?**  
`remove()` raises `KeyError` if the element is missing; `discard()` does not.

### Tuples

**31. What is a tuple?**  
An ordered and immutable collection. Example: `(10, 20, 30)`.

**32. How is a tuple created?**  
Usually using parentheses `()`.

**33. Difference between list and tuple?**  
A list is mutable; a tuple is immutable.

**34. What does tuple `count()` do?**  
Counts how many times a value appears.

**35. What does tuple `index()` do?**  
Returns the index of the first occurrence of a value.

**36. What is `isinstance()`?**  
Checks whether an object belongs to a particular type or class. Example: `isinstance((1, 2), tuple)`.

---

## Practical 4 – Functions and Modules

### Functions

**1. What is a function?**  
A reusable block of code that performs a specific task.

**2. Which keyword defines a function?**  
`def`.

**3. What is a parameter?**  
A variable written in a function definition.

**4. What is an argument?**  
The actual value passed to a function when calling it.

**5. Difference between `print()` and `return`?**  
`print()` displays output; `return` sends a result back to the caller.

### Recursion

**6. What is recursion?**  
When a function calls itself.

**7. What is a base condition?**  
The condition that stops recursive calls.

**8. What happens if there is no base condition?**  
The calls may continue until Python raises `RecursionError`.

**9. What is the Fibonacci series?**  
A sequence where each term is the sum of the previous two. Example: `0, 1, 1, 2, 3, 5, 8`.

**10. How does recursive palindrome checking work?**  
It compares the first and last characters, then checks the remaining middle part recursively.

**11. How does recursive binary conversion work?**  
It repeatedly divides the number by 2 and combines the remainders in reverse order through recursive calls.

### Lambda, map, filter, and reduce

**12. What is a lambda function?**  
A small anonymous function written using `lambda`.

**13. What is its syntax?**  
`lambda arguments: expression`.

**14. What does `map()` do?**  
Applies a function to every element of an iterable.

**15. What does `filter()` do?**  
Selects elements that satisfy a condition.

**16. What does `reduce()` do?**  
Combines iterable elements into one result.

**17. From where is `reduce()` imported?**  
From the `functools` module.

**18. What is an anonymous function?**  
A function without a regular `def` name, commonly created using `lambda`.

### Modules

**19. What is a module?**  
A Python file containing reusable functions, classes, or variables.

**20. Which keyword imports a module?**  
`import`.

**21. What is a built-in module?**  
A module supplied by Python, such as `math`, `random`, or `calendar`.

**22. What is a user-defined module?**  
A Python file created by the programmer for reusable code.

**23. How do you call a function from an imported module?**  
Using dot notation. Example: `calculator.add(10, 20)`.

---

## Practical 5 – Object-Oriented Programming (OOP)

### Basic concepts

**1. What is OOP?**  
Object-Oriented Programming is a programming approach based on classes and objects.

**2. What is a class?**  
A blueprint for creating objects.

**3. What is an object?**  
An instance of a class.

**4. What is an attribute?**  
A variable associated with a class or object.

**5. What is a method?**  
A function defined inside a class.

**6. What is a constructor?**  
A special method used to initialize an object. In Python, `__init__()` is commonly used for this purpose.

**7. What is `self`?**  
It refers to the current object. It is a conventional parameter name, not a Python keyword.

### OOP principles

**8. What are the four pillars of OOP?**  
Encapsulation, inheritance, polymorphism, and abstraction.

**9. What is encapsulation?**  
Combining data and methods in a class and controlling access to them.

**10. What is inheritance?**  
Creating a class that reuses or extends another class's features.

**11. What is multiple inheritance?**  
One child class inherits from two or more parent classes.

**12. What is polymorphism?**  
The same interface or operation can have different behaviours.

**13. What is abstraction?**  
Hiding implementation details and exposing essential features.

**14. What is method overriding?**  
A child class provides its own implementation of a parent class method.

**15. Does Python support traditional method overloading?**  
Not in the same way as Java. Default arguments or variable-length arguments can provide similar behaviour.

**16. What is operator overloading?**  
Defining how an operator behaves with objects of a class.

**17. Which special method is used to overload `+`?**  
`__add__()`.

**18. What are magic methods?**  
Special methods with double underscores, such as `__init__()`, `__str__()`, and `__add__()`.

### Exception handling

**19. What is an exception?**  
An error or unusual event that occurs during program execution.

**20. What is exception handling?**  
Handling runtime errors so the program can respond properly.

**21. What is `try`?**  
Contains code that may raise an exception.

**22. What is `except`?**  
Handles an exception raised in the `try` block.

**23. What is `finally`?**  
A block that executes whether an exception occurs or not.

**24. What does `raise` do?**  
Manually raises an exception.

**25. Name common exceptions.**  
`ValueError`, `TypeError`, `ZeroDivisionError`, `IndexError`, `KeyError`, and `FileNotFoundError`.

---

## Practical 6 – Data Structures using Python

### General concepts

**1. What is a data structure?**  
A way of organizing and storing data for efficient access and modification.

**2. What are the two broad types of data structures?**  
Linear and non-linear.

**3. What is a linear data structure?**  
Elements are arranged sequentially. Examples: linked list, stack, and queue.

**4. What is a non-linear data structure?**  
Elements are arranged hierarchically or as a network. Examples: tree and graph.

### Linked list

**5. What is a linked list?**  
A collection of nodes connected through references.

**6. What is a node?**  
An element containing data and a reference to the next node.

**7. What is the head?**  
The first node of a linked list.

**8. What is traversal?**  
Visiting nodes one by one.

**9. What are common linked-list operations?**  
Insertion, deletion, traversal, and searching.

**10. What is a singly linked list?**  
Each node points to the next node only.

**11. What is a doubly linked list?**  
Each node has references to both the previous and next nodes.

**12. What does `None` represent in a linked list?**  
The absence of a next node, usually at the end of the list.

### Stack

**13. What is a stack?**  
A linear data structure following LIFO.

**14. What is LIFO?**  
Last In, First Out. The last inserted item is removed first.

**15. What are push and pop?**  
`push` inserts an item; `pop` removes the top item.

**16. What is peek?**  
It reads the top item without removing it.

**17. What are stack overflow and underflow?**  
Overflow is attempting to insert into a full fixed-size stack; underflow is attempting to remove from an empty stack.

**18. Give an example of a stack.**  
A stack of plates or an undo operation.

### Queue and deque

**19. What is a queue?**  
A linear data structure following FIFO.

**20. What is FIFO?**  
First In, First Out. The first inserted item is removed first.

**21. What are enqueue and dequeue?**  
Enqueue inserts an item; dequeue removes an item.

**22. Give a real-life example of a queue.**  
People waiting in a line.

**23. What is a deque?**  
A Double-Ended Queue that allows insertion and deletion at both ends.

**24. Which Python module provides deque?**  
`collections`.

**25. What do `appendleft()` and `popleft()` do?**  
`appendleft()` inserts at the left end; `popleft()` removes from the left end.

**26. Difference between stack and queue?**  
Stack uses LIFO; queue uses FIFO.

---

## Practical 7 – File Handling in Python

### Basic concepts

**1. What is file handling?**  
File handling means creating, reading, writing, updating, and closing files using a program.

**2. Why is file handling used?**  
To store data permanently so it can be used after the program ends.

**3. Which function opens a file?**  
`open()`.

**4. What is the syntax of `open()`?**  
`open("filename", "mode")`.

**5. What does `close()` do?**  
Closes the file and releases its resources.

**6. Why should we close a file?**  
To ensure data is saved and system resources are released.

**7. What is the `with` statement used for in file handling?**  
It automatically closes the file when the block finishes, even if an exception occurs.

Example:
```python
with open("data.txt", "r") as file:
    content = file.read()
```

### File modes

**8. What are the common file modes?**

| Mode | Meaning |
|---|---|
| `r` | Read; file must exist |
| `w` | Write; creates or overwrites a file |
| `a` | Append; adds data at the end |
| `x` | Create a new file; fails if it exists |
| `b` | Binary mode modifier |
| `t` | Text mode; default mode |
| `r+` | Read and write |

**9. Difference between `w` and `a`?**  
`w` overwrites existing content; `a` adds new content at the end.

**10. What happens if we open a missing file in `r` mode?**  
Python raises `FileNotFoundError`.

**11. What happens if we open a file in `w` mode and it already exists?**  
Its existing content is erased before new content is written.

### File methods

**12. What does `read()` do?**  
Reads file content. It can read the whole file or a specified number of characters/bytes.

**13. What does `readline()` do?**  
Reads one line at a time.

**14. What does `readlines()` do?**  
Returns the file's lines as a list.

**15. What does `write()` do?**  
Writes a string to a file.

**16. What does `writelines()` do?**  
Writes multiple strings from an iterable. It does not add newline characters automatically.

**17. What does `tell()` do?**  
Returns the current position of the file pointer.

**18. What does `seek()` do?**  
Moves the file pointer to a specified position.

**19. What is a file pointer?**  
It indicates the current position from which the next read or write operation takes place.

**20. What is the difference between text and binary files?**  
Text files store readable characters; binary files store data as bytes.

**21. What is EOF?**  
EOF means End Of File, the point where no more data is available to read.

**22. Name common file-handling exceptions.**  
`FileNotFoundError`, `PermissionError`, and `OSError`.

### Small examples

Read a file:
```python
with open("data.txt", "r") as f:
    print(f.read())
```

Write to a file:
```python
with open("data.txt", "w") as f:
    f.write("Hello Python")
```

Append to a file:
```python
with open("data.txt", "a") as f:
    f.write("\nNew line")
```

**23. What is the difference between `read()` and `readline()`?**  
`read()` reads multiple or all characters; `readline()` reads one line.

---

## Practical 8 – GUI Programming using Python

**1. What is GUI?**  
GUI stands for Graphical User Interface. It lets users interact through windows, buttons, and text fields.

**2. What is Tkinter?**  
Python's standard library for creating graphical desktop applications.

**3. What is a widget?**  
A GUI component such as a label, button, or entry field.

**4. What is an event?**  
An action such as a button click or key press.

**5. What is event-driven programming?**  
A programming style in which code responds to events such as clicks or keyboard input.

**6. What does `command=login` do?**  
It tells a button to call the `login()` function when clicked. Do not write `command=login()` because that calls it immediately during widget creation.

**7. What is input validation?**  
Checking that the user's input is present and valid before processing it.

**8. Is a hardcoded login secure?**  
No. It is suitable only for a simple demonstration. Real applications need secure credential storage and verification.

---

## Practical 9 – Tkinter (Important GUI Concepts)

> **Focus on this practical carefully.** These questions explain what the window, Label, Frame, and other widgets do, along with their common parameters.

### A. Window basics

**1. What is a window in Tkinter?**  
A window is the main visible area of a GUI application where widgets are placed.

**2. How do we create the main window?**  
Using `root = Tk()` or `root = tk.Tk()`.

**3. What is `root`?**  
It is a variable holding the main Tkinter window object. The name `root` is a convention; another name can be used.

**4. What does `Tk()` do?**  
Creates the main application window and starts the Tkinter interface setup.

**5. What does `title()` do?**  
Sets the text displayed in the window's title bar.

Example: `root.title("Student Form")`.

**6. What does `geometry()` do?**  
Sets the window size using a string such as `"500x400"` (width × height).

**7. How many arguments does `geometry()` take?**  
It normally takes one geometry string, such as `"500x400"`.

**8. What does `resizable(False, False)` do?**  
Prevents the user from resizing the window horizontally and vertically.

**9. What does `mainloop()` do?**  
Starts Tkinter's event loop and keeps the window open to respond to user actions.

**10. What is `Toplevel()`?**  
It creates an additional window separate from the main root window.

### B. Label widget

**11. What is a Label?**  
A Label is a widget used to display text or an image. It is commonly used for headings and field names.

**12. Why do we use Label?**  
To show information or instructions to the user, such as “Enter Name” or “Password”.

**13. What is the basic syntax of Label?**
```python
label = Label(parent, text="Enter Name")
```

**14. How many parameters does Label have?**  
There is no single fixed number. Its basic constructor is `Label(master=None, cnf={}, **kw)`: it needs a parent/master widget, and it accepts many optional keyword settings. In normal beginner programs, we commonly use around 3–6 settings.

**15. What are the common Label parameters?**

| Parameter | Purpose |
|---|---|
| `master` / parent | Window or Frame that contains the Label |
| `text` | Text to display |
| `font` | Font family, size, and style |
| `bg` | Background colour |
| `fg` | Text colour |
| `width` | Width of the Label in text units |
| `height` | Height in text lines |
| `padx` | Horizontal internal padding |
| `pady` | Vertical internal padding |
| `anchor` | Position of content inside the Label |
| `justify` | Alignment of multiple lines of text |
| `image` | Image to display |
| `relief` | Border style |

**16. What are `bg` and `fg`?**  
`bg` means background colour; `fg` means foreground (usually text) colour.

**17. What is `font`?**  
It sets the font family, size, and optionally style. Example: `font=("Arial", 14, "bold")`.

**18. What is `padx` and `pady`?**  
They add horizontal and vertical internal space around a widget's content.

### C. Frame widget

**19. What is a Frame?**  
A Frame is a container widget used to group and organize other widgets.

**20. Why do we use Frame?**  
To divide a window into sections and manage related widgets together. For example, all form labels and entry boxes can be placed inside one Frame.

**21. What is the basic syntax of Frame?**
```python
frame = Frame(root)
```

**22. How many parameters does Frame have?**  
There is no fixed number. Its constructor accepts a parent/master and optional configuration settings (`Frame(master=None, cnf={}, **kw)`). Common settings include `bg`, `width`, `height`, `relief`, `borderwidth`, `padx`, and `pady`.

**23. What is the difference between Window and Frame?**  
A Window is the main application area. A Frame is a container placed inside a window to organize widgets.

**24. Can a Frame contain other widgets?**  
Yes. Labels, Buttons, Entry fields and even other Frames can be placed inside a Frame.

### D. Other important widgets

**25. What is a Button?**  
A clickable widget used to perform an action.

**26. What are common Button parameters?**  
`text`, `command`, `width`, `height`, `font`, `bg`, `fg`, and `state`.

**27. What is an Entry widget?**  
A widget used to accept single-line text input.

**28. What are common Entry methods?**  
`get()` reads the value, `insert()` adds text, and `delete()` removes text.

**29. What does `show="*"` do in Entry?**  
It hides typed characters, commonly for passwords.

**30. What is Text widget?**  
A widget used to accept or display multiple lines of text.

**31. Difference between Entry and Text?**  
Entry is for single-line input; Text is for multi-line input.

**32. What is Checkbutton?**  
A widget that lets the user select or deselect an option. Multiple Checkbuttons can be selected.

**33. What is Radiobutton?**  
A widget used to select one option from a group, usually connected to the same control variable.

**34. Difference between Checkbutton and Radiobutton?**  
Checkbutton allows multiple selections; Radiobutton normally allows only one selection from a group.

**35. What is OptionMenu?**  
A dropdown widget used to select one option from a list.

**36. What is messagebox?**  
A module that displays popup messages such as information, warning, or error messages.

**37. What is `StringVar()`?**  
A Tkinter variable that stores a string and can be linked to widgets.

### E. Layout managers

**38. What is a layout manager?**  
It controls the position and arrangement of widgets inside a parent widget.

**39. What are the three main layout managers?**  
`pack()`, `grid()`, and `place()`.

**40. What does `pack()` do?**  
Arranges widgets relative to each other or the available space, commonly top, bottom, left, or right.

**41. What does `grid()` do?**  
Arranges widgets in rows and columns.

**42. What does `place()` do?**  
Positions widgets at specific coordinates or relative positions.

**43. Difference between pack, grid and place?**  
`pack()` arranges automatically; `grid()` uses rows and columns; `place()` uses coordinates.

**44. Can pack() and grid() be mixed?**  
Do not use them to manage widgets inside the same parent container. They can be used in separate Frames.

**45. What are common pack() parameters?**  
`side`, `fill`, `expand`, `padx`, `pady`, and `anchor`.

**46. What are common grid() parameters?**  
`row`, `column`, `padx`, `pady`, `sticky`, `rowspan`, and `columnspan`.

**47. What are common place() parameters?**  
`x`, `y`, `width`, `height`, `relx`, and `rely`.

### F. Important parameter counts – quick answer

| Widget / method | Basic form | What to remember |
|---|---|---|
| `Tk()` | `Tk()` | Usually called without arguments to create the main window |
| `Label()` | `Label(parent, **options)` | Parent plus many optional settings; no fixed total |
| `Frame()` | `Frame(parent, **options)` | Parent plus many optional settings; no fixed total |
| `Button()` | `Button(parent, **options)` | Parent, text, command and other optional settings |
| `Entry()` | `Entry(parent, **options)` | Parent plus optional settings such as width and show |
| `geometry()` | `geometry("500x400")` | One size string |
| `title()` | `title("My App")` | One title string |
| `mainloop()` | `mainloop()` | No required argument |
| `pack()` | `pack(**options)` | Optional layout settings |
| `grid()` | `grid(**options)` | Commonly row and column plus optional settings |

**Viva tip:** If asked “How many parameters does Label have?”, say: “It does not have a fixed number of commonly used parameters. It takes a parent widget and supports many optional keyword options such as text, font, bg, fg, width and height.”

### G. Small Tkinter example to understand the widgets

```python
import tkinter as tk

root = tk.Tk()
root.title("My First Window")
root.geometry("350x200")

frame = tk.Frame(root)
frame.pack(pady=15)

label = tk.Label(frame, text="Enter your name")
label.grid(row=0, column=0, padx=5, pady=5)

entry = tk.Entry(frame)
entry.grid(row=0, column=1, padx=5, pady=5)

button = tk.Button(root, text="Submit")
button.pack(pady=10)

root.mainloop()
```

**Explain this example:**
- `Tk()` creates the main window.
- `title()` sets the window title.
- `geometry()` sets its size.
- `Frame()` creates a container.
- `Label()` displays text.
- `Entry()` accepts input.
- `Button()` creates a clickable button.
- `pack()` and `grid()` arrange widgets.
- `mainloop()` keeps the window active.

---

## Practical 10 – Threads in Python

### Threading basics

**1. What is a thread?**  
A unit of execution within a process.

**2. What is multithreading?**  
Running multiple threads concurrently within one process.

**3. Which module is used for threading?**  
`threading`.

**4. What does `Thread()` do?**  
Creates a thread object.

**5. What does `start()` do?**  
Starts the thread's execution.

**6. What does `join()` do?**  
Waits for a thread to finish.

**7. Difference between `start()` and `run()`?**  
`start()` runs the target in a new thread; calling `run()` directly behaves like a normal method call.

**8. What is the main thread?**  
The initial thread in a program.

### Synchronization

**9. What is synchronization?**  
Coordinating access to shared data or resources between threads.

**10. Why is synchronization needed?**  
To prevent race conditions and inconsistent results.

**11. What is a race condition?**  
When a result depends on the timing of threads accessing shared data.

**12. What is a Lock?**  
A mechanism that allows one thread at a time into a protected section.

**13. What does `acquire()` do?**  
Acquires the lock.

**14. What does `release()` do?**  
Releases the lock.

**15. What does `with lock:` do?**  
Acquires the lock for the block and releases it automatically afterward.

**16. What is a critical section?**  
A part of code that accesses shared resources and needs protection.

### Priority Queue

**17. What is a Priority Queue?**  
A queue that removes elements according to priority rather than simple insertion order.

**18. Which module provides `PriorityQueue`?**  
`queue`.

**19. What does `put()` do?**  
Inserts an item into the queue.

**20. What does `get()` do?**  
Removes and returns the next item according to priority.

**21. Does a smaller priority number come first in Python's PriorityQueue?**  
Yes. For example, priority 1 is returned before priority 2.

**22. What is a thread-safe queue?**  
A queue designed to be safely accessed by multiple threads.

**23. What is the producer-consumer problem?**  
A problem where producer threads add data and consumer threads retrieve and process it.

**24. What is GIL?**  
Global Interpreter Lock. In standard CPython builds, it limits simultaneous execution of Python bytecode by multiple threads in one interpreter.

---

## Common Python functions and statements – Quick Revision

| Function / statement | Purpose |
|---|---|
| `print()` | Displays output |
| `input()` | Accepts user input |
| `type()` | Returns an object's type |
| `len()` | Returns number of items or characters |
| `range()` | Generates a sequence of integers |
| `sum()` | Adds values |
| `max()` / `min()` | Returns largest / smallest value |
| `sorted()` | Returns a sorted list from an iterable |
| `round()` | Rounds a number |
| `abs()` | Returns absolute value |
| `isinstance()` | Checks an object's type |
| `open()` | Opens a file |
| `read()` | Reads file content |
| `write()` | Writes to a file |
| `append()` | Adds an element to a list; file appending uses `open()` mode `"a"` |
| `import` | Imports a module |
| `def` | Defines a function |
| `class` | Defines a class |
| `return` | Returns a value from a function |
| `try` / `except` | Handles exceptions |
| `with` | Manages a context, such as automatically closing a file or releasing a lock |

## Rapid-fire revision – 20 key questions

1. **What is Python?** – A high-level, interpreted programming language.
2. **What is a list?** – An ordered, mutable collection.
3. **What is a tuple?** – An ordered, immutable collection.
4. **What is a dictionary?** – A collection of key-value pairs.
5. **What is a set?** – An unordered collection of unique values.
6. **What is recursion?** – A function calling itself.
7. **What is lambda?** – An anonymous function.
8. **What is a module?** – A Python file containing reusable code.
9. **What is a class?** – A blueprint for objects.
10. **What is an object?** – An instance of a class.
11. **What is inheritance?** – Reusing features of another class.
12. **What is an exception?** – An error during program execution.
13. **What is a linked list?** – Connected nodes that store data.
14. **What is LIFO?** – Last In, First Out.
15. **What is FIFO?** – First In, First Out.
16. **What is deque?** – A double-ended queue.
17. **What is file handling?** – Reading from and writing to files.
18. **What is Tkinter?** – Python's standard GUI library.
19. **What is a Frame?** – A container used to group widgets.
20. **What is a thread?** – A unit of execution within a process.

## How to explain any practical in the viva

Use this simple order:

1. **Aim:** What the program is designed to do.
2. **Concept:** Which Python topic is used.
3. **Logic:** Explain the main steps.
4. **Functions:** Explain important methods or keywords.
5. **Output:** Tell what result the program produces.

Example – Stack program:

“This program implements a stack using a Python list. A stack follows LIFO, which means Last In, First Out. I use `append()` to insert an element and `pop()` to remove the top element.”

## Final revision advice

- Learn the definition of each topic in one or two sentences.
- Practise explaining your own code, especially the purpose of important lines.
- Revise differences: list vs tuple, stack vs queue, `start()` vs `join()`, `pack()` vs `grid()`, and `read()` vs `readline()`.
- For Tkinter, remember: **Window = main application area; Frame = container; Label = displays text; Entry = accepts input; Button = performs an action.**
- Practicals 7 and 9 are included as File Handling and Tkinter. If your college's exact practical sheet uses different subtopics, add those specific questions too.
