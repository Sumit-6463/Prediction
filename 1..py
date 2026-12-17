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




1.  To find all the prime numbers in the interval 0 to 100 

for num in range(2, 101):
prime = True

for i in range(2, int(num ** 0.5) + 1):
if num % i == 0:
prime = False
break

if prime:
print(num, end=" ")


2.  To check if the given number is Armstrong no or not 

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


3.  To check if the given char is vowel or consonant 

ch = input("Enter a character: ")

if ch.lower() in "aeiou":
   print("Vowel")
else:
   print("Consonant")


4.  Write a  Program to Take in the Marks of 3 Subjects and Display the Grade 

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

print("Percentage:", round(percentage,2))
print("Grade:", grade)


5.  To add two matrices 

a = [[5, -1], [2, 9]]
b = [[2, 8], [7, -2]]

result = [[0, 0], [0, 0]]

for i in range(2):
   for j in range(2):
       result[i][j] = a[i][j] + b[i][j]

print("Result:")
for row in result:
   print(row)


6.  To convert a month's name to a number of days. 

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


7.  To check the validity of password input by users

           Validation: 
          * At least 1 letter between [a-z] and 1 letter between [A-Z]. 
          * At least 1 number between [0-9].
          * At least 1 character from [$#@].
          * Minimum length 6 characters.
          * Maximum length 16 characters. 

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


8.   To check if a number is palindrome or not 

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




1. 
