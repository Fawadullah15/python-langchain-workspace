# =========================
# PYTHON BASICS IN ONE FILE
# =========================

# ---- 1. PRINTING OUTPUT ----
print("Hello, Python")
print("Learning starts here")

# ---- 2. VARIABLES AND DATA TYPES ----
name = "Fawadullah"      # string
age = 20                # integer
height = 5.9            # float
is_student = True       # boolean

print(name)
print(age)
print(height)
print(is_student)

# ---- 3. TYPE CHECKING ----
print(type(name))
print(type(age))
print(type(height))
print(type(is_student))

# ---- 4. USER INPUT ----
user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))

print("Your name is", user_name)
print("Your age is", user_age)

# ---- 5. BASIC OPERATORS ----
a = 10
b = 3

print(a + b)   # addition
print(a - b)   # subtraction
print(a * b)   # multiplication
print(a / b)   # division
print(a % b)   # remainder
print(a ** b)  # power

# ---- 6. COMPARISON OPERATORS ----
print(a > b)
print(a < b)
print(a == b)
print(a != b)

# ---- 7. LOGICAL OPERATORS ----
x = True
y = False

print(x and y)
print(x or y)
print(not x)

# ---- 8. IF ELSE CONDITIONS ----
marks = 75

if marks >= 80:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")

# ---- 9. LOOPS ----

# for loop
for i in range(1, 6):
    print("Number:", i)

# while loop
count = 1
while count <= 5:
    print("Count:", count)
    count += 1

# ---- 10. LISTS ----
numbers = [1, 2, 3, 4, 5]

print(numbers)
print(numbers[0])        # first item
numbers.append(6)        # add item
numbers.remove(3)        # remove item

for num in numbers:
    print(num)

# ---- 11. TUPLES ----
colors = ("red", "green", "blue")
print(colors)
print(colors[1])

# ---- 12. SETS ----
unique_numbers = {1, 2, 3, 3, 4}
print(unique_numbers)

# ---- 13. DICTIONARIES ----
student = {
    "name": "Ali",
    "age": 21,
    "course": "AI"
}

print(student)
print(student["name"])

student["age"] = 22

for key, value in student.items():
    print(key, ":", value)

# ---- 14. FUNCTIONS ----
def greet(person):
    return "Hello " + person

print(greet("World"))

# function with default value
def power(base, exp=2):
    return base ** exp

print(power(5))
print(power(5, 3))

# ---- 15. LAMBDA FUNCTION ----
square = lambda n: n * n
print(square(4))

# ---- 16. STRING METHODS ----
text = "python is fun"

print(text.upper())
print(text.lower())
print(text.title())
print(text.replace("fun", "powerful"))

# ---- 17. FILE HANDLING ----
file = open("sample.txt", "w")
file.write("Hello from Python")
file.close()

file = open("sample.txt", "r")
print(file.read())
file.close()

# ---- 18. EXCEPTION HANDLING ----
try:
    num = int(input("Enter a number: "))
    print(10 / num)
except ValueError:
    print("Please enter a valid number")
except ZeroDivisionError:
    print("Division by zero is not allowed")
finally:
    print("Done")

# ---- 19. MODULE IMPORT ----
import math

print(math.sqrt(16))
print(math.pi)

# ---- 20. SIMPLE CLASS ----
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print("Name:", self.name)
        print("Age:", self.age)

p1 = Person("Sara", 23)
p1.info()

# ---- END ----
print("You just touched the core of Python")