"""num = []

n= int(input("enter the number of elements: "))

##print(n)

## this for loop is for getting the input from user how many elements he will enter
for i in range(n):
    while True:
        element = input(f"enter the element {i + 1}:")
        ##checking the entered elements are integer or not
        if element.isdigit():
            #num.append(int(element))
            num.append(element)
            break
        else:
            print("invalid input")
    num.append(element)

max_num=max(num)
min_num=min(num)
'''
#sum and average
total=sum(num)
average=total/len(num)
'''

##displaying the list
print("the list of the elements is ",num)
print("the maximum number is ",max_num)
print("the minimum number is ",min_num)
'''
print("the average number is ",average)
print("the total number is ",total)
'''
## even and odd in the list
##total number of odd and even in the list
##assecneding order and descending order
"""

"""
## for little high math operations we are using library is math.lib
##in this we use floor ,ceil,sqrt
##arithmatic operators
##+,*,-,/,//
o,o.o,o.oo are false when you give bool(range(0))
0to 255 hain to dont allocate new memory for make variable value
if it is above 255 then it is same variable value also then it dont allocate
2*3**3 first it will execute the 3**3 and then 2*

cigars = int(input("Enter the number of cigars: "))
is_weekend =input("enter whether it is weekend or not by true are false")
if is_weekend == false:
    if cigars >= 40 or cigars <= 60:
        print("party is successful")
    else:
        print("party is not successful")
elif cigars >40 and is_weekend == true:
        print("party is successful")
else:
    print("party is not successful")

speed=int(input("enter the speed of bike: "))
is_birthday=input("enter whether it is your birthday as yes or no: ")

if is_birthday == "yes":
    if speed < 60:
        result=0
        print("the speed of bike is less than 60",result)
    elif speed >= 61 or speed<=81:
        result=1
        print("the speed of bike is greater than 81",result)
    else :
        result=2
        print("the speed of bike in high speed", result)
else:
    if speed <= 65:
        result=0
        print("the speed of bike is less than 65",result)
    elif speed < 65 or speed <= 85:
        result=1
        print("the speed of bike is greater than 85",result)
    else:
        result=2
        print("the speed of bike in low speed", result)



if __name__=='__main__':
    main()
    imran()

def imran():
    print("imran is eating")

def main():
    print("hello world")

if __name__ == '__main__':
    imran()
    main()

#loops
#for
#while
#do-while
#for-each
def patterns():
    #no need to intialize if we are starting from 0 just need to upto range the loop should run do not need to and increment in simple program
    for i in range(1,5+1,1):
        print("*",end=" ")
if __name__ == '__main__':
    patterns()

    
def patterns():
    #no need to intialize if we are starting from 0 just need to upto range the loop should run do not need to and increment in simple program
    for j in range(5):## this follows no of rows ##thus this is repeating the below loop
        for i in range(5): ## this follow no of columns ##thus this loop is repeating 5 time 
            print("*",end=" ")
        print()
if __name__ == '__main__':
    patterns()
    
def patterns():
    #no need to intialize if we are starting from 0 just need to upto range the loop should run do not need to and increment in simple program
    for j in range(1,5+1):## this follows no of rows ##thus this is repeating the below loop
        for i in range(1,5+1): ## this follow no of columns ##thus this loop is repeating 5 time
            print(i,end=" ")
        print()
if __name__ == '__main__':
    patterns()

def patterns():
    #no need to intialize if we are starting from 0 just need to upto range the loop should run do not need to and increment in simple program
    for j in range(1,5+1):## this follows no of rows ##thus this is repeating the below loop
        for i in range(1,5+1): ## this follow no of columns ##thus this loop is repeating 5 time
            if j==1 or j==5 or i==1 or i==5 : #j means rows i means coloumns
                print("*",end=" ")
            else :
                print(" ",end=" ")
        print()
if __name__ == '__main__':
    patterns()

def patterns():
    #no need to intialize if we are starting from 0 just need to upto range the loop should run do not need to and increment in simple program
    n=int(input("enter the number: "))
    for j in range(1,n+1):## this follows no of rows ##thus this is repeating the below loop
        for i in range(1,n+1): ## this follow no of columns ##thus this loop is repeating 5 time
            if j==1 or j==n or i==1 or i==n : #j means rows i means coloumns
                print("*",end=" ")
            else :
                print(" ",end=" ")
        print()
if __name__ == '__main__':
    patterns()

def patterns():
    #no need to intialize if we are starting from 0 just need to upto range the loop should run do not need to and increment in simple program
    n=int(input("enter the number: "))
    count=1
    for j in range(1,n+1):## this follows no of rows ##thus this is repeating the below loop
        for i in range(1,n+1): ## this follow no of columns ##thus this loop is repeating 5 time
            if count < 10:
                print("0",end="")
            print(count," ",end="")
            count=count+1
        print()
if __name__ == '__main__':
    patterns()  



def patterns():
    n=int(input())
    for i  in range(1,n+1):
        for j in range(1,i+1):
            print("*",end=" ")
        print()

if __name__ == '__main__':
    patterns()

def patterns():
    n=int(input())
    for i  in range(1,n+1):
        for j in range(1,i+1):
            print(j,end=" ")
        print()

if __name__ == '__main__':
    patterns()


def patterns():
    n=int(input())
    for i  in range(1,n+1):
        for j in range(1,i+1):
            print("*",end=" ")
        print()

if __name__ == '__main__':
    patterns()


def patterns():
    n=int(input())
    for i  in range(1,n+1):
        for k in range(1,n-i+1):
            print(" ",end="")
        for j in range(1,i+1):
            print("*",end="")
        print()

if __name__ == '__main__':
    patterns()


def patterns():
    n=int(input())
    for i  in range(1,n+1):
        for k in range(1,n-i+1):
            print(" ",end="")
        for j in range(1,i+1):
            if i==1 or i==n or j==1 or j==i:
                print("* ",end="")
            else:
                print("  ",end="")
        print()

if __name__ == '__main__':
    patterns()
"""
"""
a= 3+6j
print(type(a))

b=3>8
print(b)

#this keyword is used to know the binary value of the data stored inthe vaariable
a=24
print(bin(a))

a=-24
print(bin(a))

a=0o45 # printing in the decial values
print(a)

a= 0x45 #printing the decimal in the hexa ddecimal
print(a) #print always in decimal

a= 0b100
print(a)


lst=[25,45,65,2,5]
print(lst)


d={
    "Id":1,
    "name":"dasthageer khan"
}
d["email"]="dasthageerkhan07@gmail.com"
print(d["email"])
d["ph.no"]="8309980142"
print(d)

a=3.4
print(a)
print(type(a))

b=complex(a,7)
print(b)
print(type(b))

a="10"
print(a)
print(type(a))

b=int(a)
print(b)
print(type(b))

print(25/2)
print(25//2)

from module import *

add()
sub()
mul()

#this is program that help how to use the bult in function
import math

#help(math)#to know how may built in packages are present
dir(math)
print(dir(math))

print(math.floor.__doc__)

help(math.factorial)##to know about the each math function which is needed
help(math.ceil)

print(math.ceil(5.1))
print(math.floor(-12.5))

import module

##to know the how many functions are present in the module of another file
help(module)

def evennumbers():

    n=int(input())

    for i in range(1,n):
        if i%2==0:
            print(i,end=" ")

if __name__ == '__main__':
    evennumbers()

def multiples():
    n=int(input())
    a=int(input())
    b=int(input())

    for i in range(1,n):
        if i%a==0 or i%b==0:
            print(i,end=" ")
if __name__ == '__main__':
    multiples()

def table():
    n=int(input())
    a=10
    for i in range(1,a+1):
        print(f"{n}*{i}={n*i}")

if __name__ == '__main__':
    table()


def factors():
    n=int(input())
    for i in range(1,n+1):
        if n%i==0:
            print(i,end=" ")

if __name__ == '__main__':
    factors()


def prime_check(n):
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True

def show_prime(n,m):
    for i in range(n,m+1):
        if prime_check(i)==True:
            print(i)

if __name__ == '__main__':
    n=int(input())
    m=int(input())
    show_prime(n,m)

#lamda function

lst =[10,13,18,15,20]

def check_even(n):
    if n% 2==0:
        return True
    else:
        return False

evn_lst=list(filter(lambda n:n%2==0,lst))
print(evn_lst)

from functools import reduce
lst =[10,13,18,15,20]

res=reduce(lambda a,b:a+b,lst)
print(res)

from functools import reduce

lst=[1,2,3,4,5]
print(lst)

square=list(map(lambda n:n*n,lst))
print(square)

def square(n):
    return n*n

sq_list=list(map(square,lst))
print(sq_list)

def prime_numbers():
    n=int(input())
    for i in range(1,n+1):
        if i%n==0:

def multiples():
    n = int(input())
    a = int(input())

    for i in range(1, n):
        if i % a == 0:
            print(i, end=" ")

if __name__ == '__main__':
    multiples()

def multiples(n,a,b):

    for i in range(1,n):
        if i%a==0 and i%b==0:
            print(i,end=" ")

def main():
    n=int(input())
    a=int(input())
    b=int(input())
    multiples(n,a,b)

if __name__ == '__main__':
    main()



def sum_digits(n):
    sum=0
    for i in range(1,n):
        sum=sum+i
    print(sum)

def main():
    n=int(input())
    sum_digits(n)

if __name__ == '__main__':
    main()

def main():
    n=int(input())
    count_digit(n)

def count_digit(n):
    count=0
    while(n>0):
        n=n//10
        count=count+1
    print(count)
if __name__ == '__main__':
    main()

n = int(input("Enter the number of elements: "))

arr = []
print("Enter the elements:")
for i in range(n):
    num = int(input())
    arr.append(num)

total = sum(arr)

print(total)

n = int(input())

arr = []

for i in range(n):
    num = int(input())
    arr.append(num)

largest = max(arr)

print(largest)

def index_largest(ar):
    max=float('-inf')
    index=0
    for i in range(1,len(ar)):

        if ar[i]>max:
            max=ar[i]
            index=i
    print(index)

n = int(input())
arr = list(map(int, input().split()))
index_largest(arr)

def array():
    n=int(input())
    arr = list(map(int, input().split()))

arr = [10, 25, 7, 42, 18]

largest = second = float('-inf')

for num in arr:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

print("Second largest element is:", second)

def imran():
    n=int(input())
    for i in range(1,n+1):
        for j in range(1,n+1):
            print(i, end=" ")
if __name__ == '__main__':

# printing the sub arrays for the array
def arrays(arr,size):
    for i in range(0,len(arr)-size):#starting from the 0 and upto size of array - size of subarray 
        for j in range(i,i+size):
            print(arr[j],end=" ")
        print()

def main():
    n=int(input())
    arr=list(map(int, input().split()))
    size = int(input())
    arrays(arr,size)

main()
def arrays(arr,size):
    for i in range(0,len(arr)-size+1):
        sum=0
        for j in range(i,i+size):
            sum=sum+arr[j]
            print(sum)
def main():
    n=int(input())
    arr=list(map(int, input().split()))
    size = int(input())
    arrays(arr,size)

main()

def print_all_subarrays(ar):
    for size in range(len(ar),0,-1):

        for i in range(0,len(ar)-size+1):
            sum=0
            for j in range(i,i+size):
                sum=sum+ar[j]
            if sum==9:
                for j in range(i,i+size):
                    print(ar[j],end=" ")
                return

class Mobile:
    #composition
    os=OS(name:"android",size:512)
    
    #aggregation
    def hasA(self,charger):
        print(charger.get_brand())
        print(charger.get_voltage())
        
def main():
    




## the below program is the example for the composition and aggregation
class heart:

    def __init__(self,weight,bpm):
        self.weight=weight
        self.bpm=bpm

    def get_weight(self):
        return self.weight
    def get_bpm(self):
        return self.bpm
class brain:

    def __init__(self,weight,color):
        self.weight=weight
        self.color=color

    def get_color(self):
        return self.color

    def get_weight(self):
        return self.weight

class bike:

    def __init__(self,brand,mileage):
        self.brand=brand
        self.mileage=mileage

    def get_brand(self):
        return self.brand
    def get_mileage(self):
        return self.mileage

class book:

    def __init__(self,name,author):
        self.name=name
        self.author=author

    def get_name(self):
        return self.name
    def get_author(self):
        return self.author

class student:
    #composition
    h1=heart(20,92)

    b1=brain(10,"pink")

    #aggregation
    def hasA(self,bike):
        print("the name of bike is :",bike.get_brand())
        print("the mileage of bike is :",bike.get_mileage())

    def hasB(self,book):
        print("the name of book is :",book.get_name())
        print("the name of author is :",book.get_author())

def main():

    s1=student()
    print("compostion")
    print("the weight of heart is :",s1.h1.get_weight())
    print("the bpm of heart is :",s1.h1.get_bpm())
    print("the weight of brain is :",s1.b1.get_weight())
    print("the color of brain is :",s1.b1.get_color())

    print("Aggregation")

    b1=bike("bullet",35)
    bk1=book(name="Python programming",author="guido van russon")

    s1.hasA(b1)
    s1.hasB(bk1)


if __name__ == '__main__':
    main()

import random

rooms = {'A': random.choice(['Dirty', 'Clean']),
         'B': random.choice(['Dirty', 'Clean'])}

agent = random.choice(['A', 'B'])

print("Initial State:", rooms, "Agent at", agent)
print("-" * 30)

for step in range(5):
    if rooms[agent] == 'Dirty':
        print(f"Step {step+1}: SUCK at {agent}")
        rooms[agent] = 'Clean'
    else:
        agent = 'B' if agent == 'A' else 'A'
        print(f"Step {step+1}: MOVE to {agent}")

    print("Rooms:", rooms)

import random

rooms={'A':random.choice(['clean','Dirty']),
       'B':random.choice(['Clean','Dirty'])}
agents=random.choice(['A', 'B'])

print("initiate state:",rooms,"Agents at",agents)
print("-" * 30)
for step in range(5):
    if rooms[agents]=='Dirty':
        print(f"Step {step+1}: suck at {agents}")
        rooms[agents]='Clean'
    else:
        agents='B' if agents == 'A' else 'A'
        print("Step {step+1} :suck at {agents}")
    print("Rooms:", rooms)

while True:
    user=input("You :").lower()

    if user=="hello":
        print("Bot: Hi !")

    elif user=="how are you":
        print("Bot: Fine ")

    elif user=="what is your name":
        print("Bot: i am a chat bot")

    elif user=="bye":
        print("Bot: GoodBye")

        break
    else:
        print("Bot: Sorry, I don't understand you")


class Car:
    def drive(self):
        pass

class Bmw(Car):
    def drive(self):
        print("Driving the bmw")

class Audi(Car):
    def drive(self):
        print("Driving the audi")

class Tesla(Car):
    def drive(self):
        print("Driving the tesla")

class CarFactory:
    @staticmethod
    def create_car(car_type):
        if car_type == "bmw":
            return Bmw()
        elif car_type == "audi":
            return Audi()
        elif car_type == "tesla":
            return Tesla()
        else:
            raise ValueError("Invalid car type")

car_type=input("enter the car type(bmw/audi/tesla):")

Car=CarFactory.create_car(car_type)

Car.drive()



class Computer:
    def __init__(self,cpu,ram,storage,gpu=None,wifi=None):
        self.cpu=cpu
        self.ram=ram
        self.storage=storage
        self.gpu=gpu
        self.wifi=wifi

    def show(self) :
        print(self.cpu,self.ram,self.storage,self.gpu,self.wifi)

pc=Computer("i7 intel","16GB","1TB","None","5GHZ")
pc.show()

class Car:
    def drive(self):
        pass
class Bmw(Car):
    def drive(self):
        print("Driving the bmw")
class Audi(Car):
    def drive(self):
        print("Driving the audi")
class Tesla(Car):
    def drive(self):
        print("Driving the tesla")

class CarFactory:
    @staticmethod
    def create_car(car_type):
        if car_type == "bmw":
            return Bmw()
        elif car_type == "audi":
            return Audi()
        elif car_type == "tesla":
            return Tesla()
        else:
            raise ValueError("Invalid car type")

car_type=input("enter the car type(bmw/audi/tesla):")
Car=CarFactory.create_car(car_type)
Car.drive()


class ControlTower:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            print("initializing in control tower")
            cls._instance = super().__new__(cls)
        return cls._instance

tower1=ControlTower()
tower2=ControlTower()
print(tower1 is tower2)



class EuropeanSocket:
    def voltage(self): 
        return 230
class USASocketInterface:
    def voltage(self):
        pass
class SocketAdapter(USASocketInterface):
    def __init__(self, european_socket):
        self.european_socket = european_socket

    def voltage(self):
        return 110  # Converts 230V to 110V


# Usage
euro_socket = EuropeanSocket()
adapter = SocketAdapter(euro_socket)
print(adapter.voltage())  # Output: 110



s1=int(input())
s2=int(input())
s3=int(input())

total=s1+s2+s3
average=total//3
print(total)
print(average)
if average>=40:
    print("pass")
else:
    print("fail")

u1=int(input("enter the current units used :"))

if u1<=100:
    p=u1*5
elif u1<200:
    p=100*5+(u1-100)*7
else:
    p=u1*10

print("the electricity bill is",p)

initial_balance=10000

w=int(input("Enter the amount to withdraw :"))
if w<=initial_balance:
    print("The remaining balance",initial_balance-w)
else:
    print("insufficient balance")

s1=int(input())
s2=int(input())
s3=int(input())

total=s1+s2+s3
average=total//3
print(total)
print(average)
if average>=90:
    print("A Grade")
elif average>=75:
    print("B Grade")
elif average>=65:
    print("C Grade")
elif average>=50:
    print("D Grade")
else:
    print("Fail")


num = int(input("Enter the number to reverse: "))
print(str(num)[::-1])
print(len(str(num)))
even_count=0
odd_count=0

for digit in str(num):
    if int(digit)//2==0:
        even_count+=1
    else:
        odd_count+=1
print(even_count)
print(odd_count)


user_name="khansab"
password=1234

u1=str(input("enter the user name :"))
p1=int(input("enter the password :"))
if u1==user_name and p1==password:
    print("login success")
else:
    print("login fail")

print("__________BILL___________")
pro="laptop"
qty=int(input("Enter the quantity :"))
price=int(input("Enter the price :"))
total=qty*price
print(total)
if total>5000:
    Discount=total*(10/100)
    print("discount you got",Discount)
    print("amount after discount",total-Discount)
else:
    print("amount no discount",total)

print("__________Accounts___________")
initial_balance = 0

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    user_input = input("Enter your option: ")

    if user_input == "1":
        print("Balance:", initial_balance)

    elif user_input == "2":
        d1 = int(input("Enter amount to deposit: "))
        initial_balance += d1
        print("Amount deposited. Current balance:", initial_balance)

    elif user_input == "3":
        w1 = int(input("Enter the amount to withdraw: "))
        if w1 <= initial_balance:
            initial_balance -= w1
            print("Remaining balance:", initial_balance)
        else:
            print("Insufficient funds!")

    elif user_input == "4":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")
        
students={'name':'dastu','age':22,'city':'San Jose'}
print(students['age'])

for key in students:
    print(key,students[key])


file=open('note.txt','w')
file.writelines("Hello World")
file.close()

students={'name':'dastu','age':22,'city':'San Jose'}
for key in students:
    print(key,students[key])

if students['city']=='San Jose':


num = int(input("Enter a number: "))

if num > 0:
    print("The number is Positive")
elif num < 0:
    print("The number is Negative")
else:
    print("The number is Zero")


n = int(input("Enter a number: "))
fact = 1

for i in range(1, n+1):
    fact *= i

print("Factorial of", n, "is", fact)


string=str(input("enter the string"))
vowels=['a', 'e', 'i', 'o', 'u']
count=0

for n in string:
    if n in vowels:
        count+=1

print(count)

students={'name':'dastu','age':22,'city':'San Jose'}

print(students['age'])
for key in students:
    print(key,students[key])
    if students[key]==22:
        print(key,students[key])

class Student:
    def __init__(self):
        self.name = "Khansab"
        self.age = 22
        self.city = "San Jose"

    def display(self):
        print(f"The details of the student: \n Name: {self.name} \n Age : {self.age} \n City: {self.city}")


if __name__ == "__main__":
    s1 = Student()
    s1.display()

class iphone:
    def __init__(self):
        super().__init__(self, )


class Person:
    def __init__(self, name, rollno):
        self.name = name
        self.rollno = rollno

class Student(Person):
    def __init__(self, name, rollno):
        self.name = name
        self.rollno = rollno

    def display(self):
        print(f"Name: {self.name}\nRoll no: {self.rollno}")


s1 = Student("Khansab", 25)
s1.display()

class bird:
    def fly(self):
        print("Birds can fly")

class parrot:
    def speak(self):
        print("Parrot can speak")

class animal(bird, parrot):
    def eat(self):
        print("Animal eats food")

A = animal()

A.eat()
A.fly()
A.speak()

class Camera:
    def photo(self):
        print("Taking photo")
class MusicPlayer:
    def music(self):
        print("playing music")
class SmartPhone(Camera, MusicPlayer):
    def call(self):
        print("calling")

S=SmartPhone()
S.photo()
S.music()
S.call()


class person:
    def __init__(self, Name, Age, salary):
        self.name = Name
        self.age = Age
        self.salary = salary

class Employee(person):
    def __init__(self, name, age, salary):
        super().__init__(name, age, salary)

    def display(self):
        print("Employee details:")
        print("Name :", self.name)
        print("Age :", self.age)
        print("Salary :", self.salary)

EMP = Employee("Naveen", 25, 100000)
EMP.display()



class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def display(self):
        print("Student details:")
        print("Name :", self.name)
        print("Marks :", self.marks)

S=Student("Naveen", 92)
S.display()

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def show_balance(self):
        print("Balance :", self.__balance)
        raise AttributeError("when access directly")

BAL=BankAccount(5000)
BAL.show_balance()


class Wallet:
    def __init__(self, balance=1000):
        self.__money = balance

    def deposit(self, amount):
        self.__money += amount          # update balance

    def withdraw(self, amount):
        if self.__money >= amount:
            self.__money -= amount
        else:
            print("Insufficient funds!")


    def show_money(self):
        print("Money available:", self.__money)


w = Wallet()

w.deposit(500)
w.show_money()
w.withdraw(500)
w.show_money()


from datetime import datetime,date,timedelta

now = datetime.now()

print(now.year,now.month,now.day)
print(now.strftime('%H:%M:%S'))

"""
