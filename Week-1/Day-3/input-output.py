# Week 1 - Day 3
# Python Input and Output Operations

# 1. Getting User Input
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# 2. Displaying Output
print("\nStudent Information")
print("Name:", name)
print("Age:", age)

# 3. Arithmetic Operations Using Input
num1 = float(input("\nEnter first number: "))
num2 = float(input("Enter second number: "))

print("\nArithmetic Results")
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Division is not possible because the second number is zero.")

# 4. Formatted Output
print(f"\nHello {name}, you are {age} years old.")
