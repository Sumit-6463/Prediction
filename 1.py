1 ######################

# A) Add Three Numbers
# Source Code

a = 22
b = 7
c = 1

sum = a + b + c

print("Sum = ", sum)



# B) Swap Two Numbers

# Using Third Variable
# Source Code

x = 12
y = 5

print("Before swapping:")
print("x =", x)
print("y =", y)

c = x
x = y
y = c

print("After swapping:")
print("x =", x)
print("y =", y)


# Without Using Third Variable
# Source Code

x = 27
y = 22

print("Before swapping:")
print("x =", x)
print("y =", y)

x, y = y, x

print("After swapping:")
print("x =", x)
print("y =", y)


# C) Calculate Area of Triangle
# Source Code

b = 4
h = 10

area_of_tri = 0.5 * b * h

print("Area of triangle = ", area_of_tri)


# D) Solve Quadratic Equation
# Source Code

import math

a = 24
b = 29
c = 5

print("a =", a)
print("b =", b)
print("c =", c)

deter = (b ** 2) - (4 * a * c)

first_root = (-b + math.sqrt(deter)) / (2 * a)
second_root = (-b - math.sqrt(deter)) / (2 * a)

print("First root:", first_root)
print("Second root:", second_root)


# E) Use Bitwise Operators
# Source Code

a = 7
b = 3

print("a =", a)
print("b =", b)

print("Bitwise AND operator:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Bitwise NOT:", ~b)
print("Bitwise NOT:", ~a)


# F) Calculate Compound Interest
# Source Code

principal = 10000
rate = 6
frequency = 12
years = 5

decimal_rate = rate / 100

# Formula: A = P * (1 + r/n)^(n*t)
final_balance = principal * (
    (1 + (decimal_rate / frequency)) ** (frequency * years)
)

interest_earned = final_balance - principal

print("Total Balance:", round(final_balance, 2))
print("Interest Earned:", round(interest_earned, 2))


# G) Generate a Random Number Between 0 and 100
# Source Code

import random as rd

num = rd.randint(0, 100)

print("Random number between 0 to 100 =", num)


# H) Display Calendar for January 2019
# Source Code

import calendar

print(calendar.month(2019, 1))


# I) Add Two Binary Numbers
# Source Code

x = "0100"
y = "0101"

result = bin(int(x, 2) + int(y, 2))[2:]

print("Addition of binary numbers", x, "and", y, "=", result)


2 ############################

# i) Find All Prime Numbers in the Interval 0 to 100
# Code

for num in range(2, 101):
    prime = True

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            prime = False
            break

    if prime:
        print(num, end=" ")


# ii) Check if the Given Number is an Armstrong Number or Not
# Code

num = int(input("Enter a number: "))
temp = num
digits = len(str(num))
sum = 0

while temp > 0:
    digit = temp % 10
    sum += digit ** digits
    temp //= 10

if sum == num:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")


# iii) Check if the Given Character is a Vowel or Consonant
# Code

ch = input("Enter a character: ")

if ch.lower() in "aeiou":
    print("Vowel")
else:
    print("Consonant")
	

# iv) Take Marks of 3 Subjects and Display the Grade
# Code

m1 = float(input("Enter marks of subject 1: "))
m2 = float(input("Enter marks of subject 2: "))
m3 = float(input("Enter marks of subject 3: "))

percentage = (m1 + m2 + m3) / 3

if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 60:
    grade = "D"
else:
    grade = "F"

print("Percentage:", round(percentage, 2))
print("Grade:", grade)



# v) Add Two Matrices
# Code

a = [[5, -1], [2, 9]]
b = [[2, 8], [7, -2]]

result = [[0, 0], [0, 0]]

for i in range(2):
    for j in range(2):
        result[i][j] = a[i][j] + b[i][j]

print("Result:")

for row in result:
    print(row)



# vi) Convert a Month's Name to a Number of Days
# Code

month = input("Enter month name: ").lower()

if month in ["january", "march", "may", "july", "august", "october", "december"]:
    days = 31
elif month in ["april", "june", "september", "november"]:
    days = 30
elif month == "february":
    days = 28
else:
    days = 0

if days:
    print("Number of days:", days)
else:
    print("Invalid month")



# vii) Check the Validity of Password Input by Users
# Validation:
# - At least 1 lowercase letter [a-z]
# - At least 1 uppercase letter [A-Z]
# - At least 1 number [0-9]
# - At least 1 special character from [$#@]
# - Minimum length: 6 characters
# - Maximum length: 16 characters
# Code

password = input("Enter password: ")

lower = upper = digit = special = False

for ch in password:
    if ch.islower():
        lower = True
    elif ch.isupper():
        upper = True
    elif ch.isdigit():
        digit = True
    elif ch in "$#@":
        special = True

if 6 <= len(password) <= 16 and lower and upper and digit and special:
    print("Valid Password")
else:
    print("Invalid Password")



# viii) Check if a Number is Palindrome or Not
# Code

num = int(input("Enter a number: "))
temp = num
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

if num == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")



3 ##########################################

# i) To merge two lists and find the second largest element using Bubble Sort
# Code-

list1 = [12, 5, 8, 20]
list2 = [15, 3, 10]

print("List 1:", list1)
print("List 2:", list2)

lst = list1 + list2

for i in range(len(lst)):
    for j in range(len(lst) - i - 1):
        if lst[j] > lst[j + 1]:
            lst[j], lst[j + 1] = lst[j + 1], lst[j]

print("Merged and sorted list:", lst)
print("Second largest element:", lst[-2])



# ii) To count uppercase letters, lowercase letters and digits in a string
# Code-

s = input("Enter a string: ")

upper = 0
lower = 0
digits = 0

for ch in s:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1

print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
print("Digits:", digits)




# iii) To count the occurrences of each word in a given sentence
# Code-

s = input("Enter a sentence: ").lower()
words = s.split()
count = {}

for word in words:
    count[word] = count.get(word, 0) + 1

print("Word occurrences:", count)



# iv) To add a key-value pair to a dictionary, search and delete a given key
# Code-

student = {"name": "Sumit", "age": 22}

print("Dictionary before:", student)

student["course"] = "MCA"
print("After adding:", student)

key = input("Enter key to search: ")

if key in student:
    print("Value:", student[key])
    del student[key]
    print("After deletion:", student)
else:
    print("Key not found")




# v) To create a dictionary of 5 students and perform dictionary operations
# Code-

students = {
    1: {"name": "Sachin", "address": "Mumbai", "age": 22, "class": "MCA", "marks": [80, 75, 85, 90, 78]},
    2: {"name": "Minu", "address": "Thane", "age": 21, "class": "MCA", "marks": [85, 88, 79, 92, 81]},
    3: {"name": "Sumit", "address": "Navi Mumbai", "age": 20, "class": "MCA", "marks": [70, 76, 82, 75, 80]},
    4: {"name": "Abhishek", "address": "Dadar", "age": 21, "class": "MCA", "marks": [90, 85, 88, 91, 87]},
    5: {"name": "Vikas", "address": "Ghatkopar", "age": 20, "class": "MCA", "marks": [78, 80, 75, 82, 84]}
}

print("Student 1:", students[1])
print("Roll numbers:", list(students.keys()))
print("Student names:", [s["name"] for s in students.values()])

students[1]["address"] = "Chembur"
print("Updated address:", students[1]["address"])

students[6] = {"name": "Priya", "address": "Vikhroli", "age": 20, "class": "TYIT", "marks": [85, 80, 90, 88, 86]}
print("After adding, total students:", len(students))

if 3 in students:
    print("Search result:", students[3]["name"])

print("First item:", next(iter(students.items())))

del students[5]
print("After deletion, total students:", len(students))




# vi) To concatenate two dictionaries and find the sum of all values
# Code-

d1 = {"a": 5, "b": 8}
d2 = {"c": 11, "d": 3}

print("Dictionary 1:", d1)
print("Dictionary 2:", d2)

d3 = d1.copy()
d3.update(d2)

print("Combined dictionary:", d3)
print("Sum of values:", sum(d3.values()))

# Output-



# vii) To add and remove set elements and perform set operations
# Code-

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("Set 1:", A)
print("Set 2:", B)

A.add(7)
print("After adding:", A)

A.remove(7)
print("After removing:", A)

print("Union:", A | B)
print("Intersection:", A & B)
print("Difference:", A - B)
print("Symmetric Difference:", A ^ B)



# viii) Perform different operations on a tuple
# Code-

t = (5, 13, 27, 9, 27)

print("Tuple:", t)
print("First element:", t[0])
print("Last element:", t[-1])
print("Slicing:", t[1:4])
print("Length:", len(t))
print("Count of 27:", t.count(27))
print("Index of 13:", t.index(13))
print("Maximum:", max(t))
print("Minimum:", min(t))
print("Sorted tuple:", tuple(sorted(t)))
print("Concatenation:", t + (22, 19))
print("Repetition:", t * 2)
print("Membership:", 30 in t)



# ix) To count the elements in a list until an element is a tuple
# Code-

lst = [7, 13, 27, "Python", 4, (1, 2), 23, 10]

print("Elements:", lst)

count = 0

for item in lst:
    if isinstance(item, tuple):
        break
    count += 1

print("Number of elements before tuple:", count)

4###############################################

# i) To check whether a string is a palindrome or not using function recursion

# Code-

def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])


text = input("Enter a string: ")
word = text.lower()

if is_palindrome(word):
    print(text, "is a palindrome")
else:
    print(text, "is not a palindrome")



# ii) To find Fibonacci series using recursion

# Code-

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


terms = int(input("Enter number of terms: "))

for i in range(terms):
    print(fibonacci(i), end=" ")


# iii) To find the binary equivalent of a number using recursion

# Code-

def binary(n):
    if n < 2:
        return str(n)
    return binary(n // 2) + str(n % 2)


num = int(input("Enter a non-negative number: "))

if num < 0:
    print("Please enter a non-negative number")
else:
    print("Binary equivalent:", binary(num))



# iv) To use lambda functions on a list to generate filtered, mapped and reduced results

# Code-

from functools import reduce

numbers = [27, 22, 13, 19, 15, 8]

filtered_list = list(filter(lambda x: x % 2 == 0, numbers))
mapped_list = list(map(lambda x: x * x, numbers))
reduced_result = reduce(lambda x, y: x + y, numbers)

print("Original list:", numbers)
print("Filtered list:", filtered_list)
print("Mapped list:", mapped_list)
print("Reduced result:", reduced_result)



# v) To convert the temperature in Celsius to Fahrenheit in a list using anonymous function

# Code-

celsius = [15, 27, 45, 37]

fahrenheit = list(map(lambda c: c * 9 / 5 + 32, celsius))

print("Celsius:", celsius)
print("Fahrenheit:", fahrenheit)


# vi) To create a Python module and access its functions by importing it into another file (Calculator program)

# Code-

# File 1: calculator.py

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


# File 2: main.py

import calculator

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", calculator.add(a, b))
print("Subtraction:", calculator.subtract(a, b))
print("Multiplication:", calculator.multiply(a, b))

if b != 0:
    print("Division:", calculator.divide(a, b))
else:
    print("Division: Not possible")

