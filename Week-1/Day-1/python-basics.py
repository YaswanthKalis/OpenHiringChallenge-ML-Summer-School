# Week 1 - Day 1
# Python Basics - Baseline Assessment

# 1. Variables and Data Types

name = "Yaswanth"
age = 19
percentage = 89.5
is_student = True

print("Name:", name)
print("Age:", age)
print("Percentage:", percentage)
print("Student:", is_student)

print("\nData Types:")
print(type(name))
print(type(age))
print(type(percentage))
print(type(is_student))


# 2. Arithmetic Operators

a = 20
b = 5

print("\nArithmetic Operations:")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)


# 3. Input and Output

number = int(input("\nEnter a number: "))

print("Entered number:", number)
print("Square:", number ** 2)


# 4. Conditional Statements

if number > 0:
    print("The number is positive")
elif number < 0:
    print("The number is negative")
else:
    print("The number is zero")


# 5. Loops

print("\nFor Loop:")
for i in range(1, 6):
    print(i)

print("\nWhile Loop:")
count = 1

while count <= 5:
    print(count)
    count += 1


# 6. Basic List Operations

numbers = [10, 20, 30, 40, 50]

print("\nList Operations:")
print("List:", numbers)
print("First Element:", numbers[0])
print("Total Elements:", len(numbers))
print("Sum:", sum(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))


# 7. Functions

def calculate_square(n):
    return n * n

print("\nFunction:")
print("Square of 5:", calculate_square(5))


# End of Python Basics Assessment
