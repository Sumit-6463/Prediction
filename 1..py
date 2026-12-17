1. To add three numbers

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
total = num1 + num2 + num3
print(f"The sum is: {total}")



2. To swap two numbers

a. Using third variable
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
temp = a
a = b
b = temp
print(f"After swap: a = {a}, b = {b}")


b. Without using third variable
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
a, b = b, a
print(f"After swap: a = {a}, b = {b}")



3. Calculate area of triangle

base = float(input("Enter base of the triangle: "))
height = float(input("Enter height of the triangle: "))
area = 0.5 * base * height
print(f"The area of the triangle is: {area}")



4. To solve quadratic equation

import cmath
a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))
discriminant = b**2 - 4 * a * c
root1 = (-b + cmath.sqrt(discriminant)) / (2 * a)
root2 = (-b - cmath.sqrt(discriminant)) / (2 * a)
print(f"Root 1: {root1}")
print(f"Root 2: {root2}")



5. To use bitwise operators

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
print(f"a & b  (Bitwise AND): {a & b}")
print(f"a | b  (Bitwise OR):  {a | b}")
print(f"a ^ b  (Bitwise XOR): {a ^ b}")
print(f"~a     (Bitwise NOT): {~a}")
print(f"a << 1 (Left Shift):  {a << 1}")
print(f"a >> 1 (Right Shift): {a >> 1}")



6. To compute compound interest given all the required values

principal = float(input("Enter principal amount: "))
rate = float(input("Enter annual interest rate (in %): "))
time = float(input("Enter time period (in years): "))
n = int(input("Enter number of times interest is compounded per year: "))
amount = principal * (1 + (rate / (100 * n))) ** (n * time)
compound_interest = amount - principal
print(f"Total Amount: {amount}")
print(f"Compound Interest: {compound_interest}")



7. To generate a random number between 0 and 100

import random
random_number = random.randint(0, 100)
print(f"Random number: {random_number}")



8. To display calendar for the January 2019

import calendar
print(calendar.month(2019, 1))


9. To add two binary numbers

bin1 = input("Enter first binary number: ")
bin2 = input("Enter second binary number: ")
result = bin(int(bin1, 2) + int(bin2, 2))[2:]
print(f"The sum is: {result}")



Hello
