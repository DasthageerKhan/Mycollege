# Task 1
def divide_numbers():
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        result = num1 / num2
        print(f"The result of division is: {result}")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except ValueError:
        print("Error: Please enter valid numeric values.")
divide_numbers()

# Task 2
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def display(self):
        print(f"Name: {self.name}, Salary: {self.salary}")
e1 = Employee("Alice", 50000)
e2 = Employee("Bob", 60000)
e1.display()
e2.display()

# Task 3
import math
class Shape:
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius ** 2
print(Rectangle(4,5).area())
print(Circle(3).area())

# Task 4
class Dog:
    def speak(self):
        return "Woof"
class Cat:
    def speak(self):
        return "Meow"
def describe(animal):
    print(animal.speak())
describe(Dog())
describe(Cat())

# Task 5
class BankAccount:
    def __init__(self):
        self.__balance = 0
    def get_balance(self):
        return self.__balance
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
account = BankAccount()
account.set_balance(1000)
print(account.get_balance())

# Task 6
# utils.py
def add(a,b): return a+b
def subtract(a,b): return a-b
# main.py
import utils
print(utils.add(5,3))
print(utils.subtract(5,3))

# Task 7
class SquareIterator:
    def __init__(self, n):
        self.n = n
        self.i = 1
    def __iter__(self):
        return self
    def __next__(self):
        if self.i <= self.n:
            result = self.i ** 2
            self.i += 1
            return result
        else:
            raise StopIteration
for val in SquareIterator(5):
    print(val)

# Task 8
def even_numbers():
    n = 0
    while True:
        yield n
        n += 2
gen = even_numbers()
for _ in range(10):
    print(next(gen))

# Task 9
import time
def log_time(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Execution time: {end-start}")
        return result
    return wrapper
@log_time
def test():
    for i in range(1000000): pass
test()

# Task 10
def check_positive(func):
    def wrapper(*args):
        if all(a > 0 for a in args):
            return func(*args)
        else:
            print("Arguments must be positive")
    return wrapper
@check_positive
def add(a,b):
    return a+b
print(add(5,3))
print(add(-1,3))

# Task 11
import os
files = os.listdir(".")
for f in files:
    if f.endswith(".txt"):
        print(f)

# Task 12
import math
r = 5
area = math.pi * r**2
circumference = 2 * math.pi * r
print(area, circumference)

# Task 13
import datetime
dob = datetime.date(2000,1,1)
today = datetime.date.today()
age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
print(age)

# Task 14
import sys
args = sys.argv[1:]
nums = [float(a) for a in args if a.isdigit()]
print(sum(nums))

# Task 15
def hanoi(n, source, target, auxiliary):
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    hanoi(n-1, source, auxiliary, target)
    print(f"Move disk {n} from {source} to {target}")
    hanoi(n-1, auxiliary, target, source)
hanoi(3, 'A', 'C', 'B')

# Task 16
from functools import lru_cache
@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)
print(fib(50))

# Task 17
products = {"A":100,"B":200,"C":300,"D":400}
expensive = sorted(products.items(), key=lambda x: x[1], reverse=True)[:3]
print(expensive)

# Task 18
set1 = {1,2,3}
set2 = {3,4,5}
print(set1 | set2)
print(set1 & set2)
print(set1 - set2)

# Task 19
from collections import Counter
with open("input.txt") as f:
    words = f.read().split()
freq = Counter(words)
top5 = freq.most_common(5)
with open("output.txt","w") as f:
    for word,count in top5:
        f.write(f"{word}: {count}\n")

# Task 20
class InvalidAgeError(Exception):
    pass
def validate_age(age):
    if age < 0 or age > 120:
        raise InvalidAgeError("Invalid age")
    else:
        print("Valid age")
try:
    validate_age(130)
except InvalidAgeError as e:
    print(e)





