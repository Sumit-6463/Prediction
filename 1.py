A)
Add three numbers
Source code -

a = 22
b = 7
c = 1
sum = a + b + c
print("Sum = ",sum)


B)
To Swap two numbers  using the third variable and without using third variable.

- Using third variable

Source code -

x = 12
y = 5

print("Before swapping :")
print("x =",x)
print("y =",y)

c = x
x = y
y = c

print("After swapping :")
print("x =",x)
print("y =",y)


- Without Using third variable

Source code -

x = 27
y = 22
print("Before swapping :")
print("x =",x)
print("y =",y)

x, y = y, x

print("After swapping :")
print("x =",x)
print("y =",y)




C)
Calculate Area of Triangle

Source code -
b = 4
h = 10

area_of_tri = 0.5 * b * h
print("Area of triangle  = ",area_of_tri)

Output -


D)
To Solve Quadratic Equation

Source code -
import math
a = 24
b = 29
c = 5
print("a =",a)
print("b =",b)
print("c =",c)
deter = (b**2) - (4 * a * c )

first_root = -b + (math.sqrt(deter) / (2*a))
second_root = -b - (math.sqrt(deter) / (2*a))

print("First_root:",first_root)
print("Second_root:",second_root)

Output -


E)
To use Bitwise Operators

Source code -
a = 7
b = 3
print("a = ",a)
print("b = ",b)

print("Bitwise AND operator : ", a & b)
print("Bitwise OR : ", a | b)
print("Bitwise XOR : ", a ^ b)
print("Bitwise NOT : ", ~b)
print("Bitwise NOT : ", ~a)

Output -



F)
To compute compound interests given all the required values

Source code -

principal = 10000
rate = 6
frequency = 12
years = 5

decimal_rate = rate / 100

# Formula: A = P * (1 + r/n)^(n*t)
final_balance = principal * ((1 + (decimal_rate / frequency)) ** (frequency * years))
interest_earned = final_balance - principal

print("Total Balance: ", round(final_balance, 2))
print("Interest Earned:", round(interest_earned, 2))

Output -


G)
To generate a random number between 0 and 100

Source code -
import random as rd

num = rd.randint(0,100)
print("Random number between 0 to 100 =",num)



H)
To display calendar for the January 2019

Source code -

import calendar
print(calendar.month(2019,1))


I)
To add two binary numbers

Source code -
x = "0100"
y = "0101"

result = bin(int(x, 2) + int(y, 2))[2:]

print("Addition of binary numbers", x, "and ",y, "=",result)
