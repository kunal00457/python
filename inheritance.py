# Multilevel inheritance
"""class firstnumber:
    def get_first(self,a):
        self.a = a

class secondnumber(firstnumber):
    def get_second(self,b):
        self.b = b

class thirdnumber(secondnumber):
    def get_third(self,c):
        self.c = c

    def add_numbers(self):
        total = self.a + self.b + self.c
        print("The sum of three number is : ", total)

obj = thirdnumber()
obj.get_first(32)
obj.get_second(42)
obj.get_third(62)
obj.add_numbers() """

# Single inheritance
# class number:
#     def __init__(self,num):
#         self.num = num

# class Table(number):
#     def print_table(self):
#         print(f"Multiplication Table of {self.num}: ")
#         for i in range(1,11):
#             print(f"{self.num} x {i} = {self.num*i}")

# num = int(input("Enter any number: "))
# obj=Table(num)
# obj.print_table()

# Multiple inheritance
# class parent1:
#     def __init__(self):
#         self.num1 = 0

# class parent2:
#     def __init__(self):
#         self.num2 = 0

# class child(parent1,parent2):
#     def multi(self):
#         self.num1=int(input("Enter any number:"))
#         self.num2=int(input("Enter any number:"))
#         pro = self.num1 * self.num2
#         print("The product of two numbers is : ", pro)

# obj = child()
# obj.multi()

# Heiarchical inheritance
class parent:
    def __init__(self):
        self.num = 0

class child1(parent):
    def sum(self,a):
        self.a = a
    def add(self):    
        self.num=int(input("Enter any number:"))
        ad = (self.num + self.a)
        print("The addition of two number is :",ad)

class child2(parent):
    def pro(self,b):
        self.b = b
    def multi(self):
        self.num=int(input("Enter any number:"))
        bd = (self.num * self.b)
        print("The multiplication of two number is :",bd)

obj = child1()
obj.sum(23)
obj.add()
obj = child2()
obj.pro(44)
obj.multi()

# Polymorphism
class Dog:
    def speak(self):
        return "woof!"

class Cat:
    def speak(self):
        return "Meow!" 
    
def animal_speak(animal):
    print(animal.speak())

animal_speak(Dog())
animal_speak(Cat())