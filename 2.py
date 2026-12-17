5 ########################################

# i) To create a class and calculate the area and perimeter of a circle

# Code-

import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

    def perimeter(self):
        return 2 * math.pi * self.radius


r = float(input("Enter radius: "))
c = Circle(r)

print("Area:", round(c.area(), 2))
print("Perimeter:", round(c.perimeter(), 2))




# ii) To implement multiple inheritance in Python

# Code-

class Father:
    def show_father(self):
        print("This is Father class")


class Mother:
    def show_mother(self):
        print("This is Mother class")


class Child(Father, Mother):
    def show_child(self):
        print("This is Child class")


obj = Child()

obj.show_father()
obj.show_mother()
obj.show_child()




# iii) To implement the same method name with different numbers of arguments

# Code-

class Calculator:
    def add(self, a, b, c=0):
        return a + b + c


obj = Calculator()

n1 = int(input("Enter number 1: "))
n2 = int(input("Enter number 2: "))
n3 = int(input("Enter number 3: "))

print("Sum of two numbers:", obj.add(n1, n2))
print("Sum of three numbers:", obj.add(n1, n2, n3))




# iv) To implement operator overloading in Python

# Code-

class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)


n1 = int(input("Enter number 1: "))
n2 = int(input("Enter number 2: "))
n3 = int(input("Enter number 3: "))

n1 = Number(10)
n2 = Number(20)

n3 = n1 + n2

print("Sum:", n3.value)




# v) To write a program which handles various exceptions in Python

# Code-

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b
    print("Division:", result)

    numbers = [10, 20, 30]
    index = int(input("Enter list index: "))
    print("Element:", numbers[index])

except ValueError:
    print("Error: Please enter a valid number")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed")

except IndexError:
    print("Error: List index out of range")

except Exception as e:
    print("Error:", e)

finally:
    print("Program execution completed")


6 ##########################################

# i) To create, traverse, insert and remove data using a Linked List

# Code-

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def insert_at_position(self, data, position):
        new_node = Node(data)

        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return

        current = self.head

        for i in range(position - 1):
            if current is None:
                print("Invalid position")
                return

            current = current.next

        if current is None:
            print("Invalid position")
            return

        new_node.next = current.next
        current.next = new_node

    def remove(self, data):
        current = self.head

        if current and current.data == data:
            self.head = current.next
            return

        while current and current.next and current.next.data != data:
            current = current.next

        if current and current.next:
            current.next = current.next.next

    def display(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


ll = LinkedList()

n = int(input("Enter number of nodes: "))

for i in range(n):
    value = int(input("Enter value: "))
    ll.insert_end(value)

print("Linked list:")
ll.display()

value = int(input("Enter value to insert: "))
position = int(input("Enter position: "))

ll.insert_at_position(value, position)

print("After insertion:")
ll.display()

value = int(input("Enter value to remove: "))

ll.remove(value)

print("After removal:")
ll.display()


# ii) Implementation of Stack using Python

# Code-

class Stack:
    def __init__(self):
        self.items = list()

    def push(self, data):
        self.items.append(data)

    def pop(self):
        if not self.items:
            return "Stack is empty"
        return self.items.pop()

    def peek(self):
        if not self.items:
            return "Stack is empty"
        return self.items[-1]

    def display(self):
        print(self.items)

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


s = Stack()

s.push(10)
s.push(20)
s.push(30)

print("Stack:")
s.display()

print("Popped element:", s.pop())
print("Top element:", s.peek())

print("Stack after pop:")
s.display()

print("Is stack empty?", s.is_empty())
print("Stack size:", s.size())



# iii) Implementation of Queue using Python

# Code-

class Queue:
    def __init__(self):
        self.items = list()

    def enqueue(self, data):
        self.items.append(data)

    def dequeue(self):
        if not self.items:
            return "Queue is empty"
        return self.items.pop(0)

    def display(self):
        print(self.items)

    def front(self):
        if not self.items:
            return "Queue is empty"
        return self.items[0]

    def rear(self):
        if not self.items:
            return "Queue is empty"
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print("Queue:")
q.display()

print("Removed element:", q.dequeue())
print("Front element:", q.front())
print("Rear element:", q.rear())

print("Queue after deletion:")
q.display()

print("Is queue empty?", q.is_empty())
print("Queue size:", q.size())



# iv) Implementation of Deque (Double-Ended Queue) using Python

# Code-

from collections import deque


class Deque:
    def __init__(self):
        self.items = deque()

    def insert_front(self, data):
        self.items.appendleft(data)

    def insert_rear(self, data):
        self.items.append(data)

    def delete_front(self):
        if not self.items:
            return "Deque is empty"
        return self.items.popleft()

    def delete_rear(self):
        if not self.items:
            return "Deque is empty"
        return self.items.pop()

    def display(self):
        print(self.items)

    def front(self):
        if not self.items:
            return "Deque is empty"
        return self.items[0]

    def rear(self):
        if not self.items:
            return "Deque is empty"
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


dq = Deque()

dq.insert_rear(10)
dq.insert_rear(20)
dq.insert_front(5)

print("Deque after insertion:")
dq.display()

print("Front element:", dq.front())
print("Rear element:", dq.rear())

print("Removed from right:", dq.delete_rear())
print("Removed from left:", dq.delete_front())

print("Deque after deletion:")
dq.display()

print("Is deque empty?", dq.is_empty())
print("Deque size:", dq.size())

# Output-

7######################################


# Q1. To open a file in write mode, write multiple lines to the file, and then close the file.

filename = "notes.txt"

# Open file in write mode ('w')
f = open(filename, "w")

lines = [
    "Python File Handling Practical\n",
    "Line 1: Files store data permanently on disk.\n",
    "Line 2: Write mode creates a new file or overwrites it.\n",
    "Line 3: Always close the file after writing.\n"
]

# Write multiple lines to the file
f.writelines(lines)

# Close the file
f.close()

print(f"Successfully wrote {len(lines)} lines to '{filename}'.")





# Q2. To read the contents of an existing file line by line and handle the exception if the file does not exist.

def read_file_lines(filename):
    try:
        with open(filename, "r") as f:
            print(f"Contents of '{filename}':")
            for line_no, line in enumerate(f, start=1):
                print(f"{line_no}: {line.strip()}")
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")


# Read an existing file (created in Q1)
read_file_lines("notes.txt")
print()

# Attempt to read a non-existent file to test exception handling
read_file_lines("missing_file.txt")


# Output-


# Q3. To ask the user for a filename, append new content to the file, and read the entire file content after the append.

filename = input("Enter the filename: ").strip()
new_text = input("Enter text to append: ")

# Open file in append mode ('a') and add new content
with open(filename, "a") as f:
    f.write(new_text + "\n")

print(f"\nContent appended to '{filename}'.")

# Read and display the complete updated file content
with open(filename, "r") as f:
    print(f"\nUpdated contents of '{filename}':")
    print(f.read())


# Output-


# Q4. To create a file, write a few lines of text, and count the number of words in the file.

filename = "story.txt"

sample_lines = [
    "Python is an easy and powerful programming language.\n",
    "File handling allows programs to read and write text files.\n",
    "Word counting splits text into individual words.\n"
]

# Create file and write lines
with open(filename, "w") as f:
    f.writelines(sample_lines)

# Read file and count words
with open(filename, "r") as f:
    content = f.read()

words = content.split()
print(f"File '{filename}' created successfully.")
print("File Content:\n" + content.strip())
print("\nTotal number of words:", len(words))


# Output-


# Q5. To open a file and copy its content into another file.

source_file = "story.txt"
destination_file = "story_copy.txt"

try:
    # Open source in read mode and destination in write mode
    with open(source_file, "r") as src, open(destination_file, "w") as dst:
        data = src.read()
        dst.write(data)

    print(f"Copied content from '{source_file}' to '{destination_file}'.")

    # Display copied file content to verify
    with open(destination_file, "r") as dst:
        print(f"\nContents of '{destination_file}':")
        print(dst.read().strip())

except FileNotFoundError:
    print(f"Error: Source file '{source_file}' not found.")


