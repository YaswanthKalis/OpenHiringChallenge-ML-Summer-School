```python
# Week 1 - Day 4
# Conditional Statements and Loops

# Exercise 1: Check whether a number is positive, negative, or zero
num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")


# Exercise 2: Check whether a number is even or odd
num = int(input("\nEnter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# Exercise 3: Find the largest of three numbers
a = int(input("\nEnter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest number:", a)
elif b >= a and b >= c:
    print("Largest number:", b)
else:
    print("Largest number:", c)


# Exercise 4: Print the multiplication table of a number
num = int(input("\nEnter a number for multiplication table: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# Exercise 5: Find the sum of numbers from 1 to N
n = int(input("\nEnter a positive number: "))

total = 0
i = 1

while i <= n:
    total += i
    i += 1

print("Sum of numbers from 1 to", n, "is:", total)
```
