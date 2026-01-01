class student:
    def __init__(self,name,city):
            self.name=name
            self.city=city
    
    def display(self):
          print(f"Name: {self.name}")
          print(f"City: {self.city}")

    def __str__(self):
        return self.name

s1=student("rahul","city")
s1.display()
print(s1)

#Oject method
class Person:
    def __init__(self,name,age):
         self.name = name
         self.age = age
    def myfuc(self):
         print("Hello my name is " + self.name)

p1 = Person("John",36)
p1.myfuc()

# Modify Object
class Person:
    def __init__(self,name,age):
         self.name = name
         self.age = age
    def myfuc(self):
        print("Hello my name is " + self.name)

p1 = Person("John",36)
p1.age=40
print(p1.age)

# Self parameter
class Person:
     def __init__(myobject,name,age):
          myobject.name = name
          myobject.age = age
     def myfun(abc):
          print("Hello my name is " + abc.name)

p1 = Person("John", 36)
p1.myfun()    

# Delete object properties
class person:
     def __init__(self,name,age):
          self.name = name
          self.age = age

     def myfunc(self):
         print("Hello my name is " + self.name)

p1 = Person("John",36)
del p1.age
print(p1.age)

# Delete object
class person:
     def __init__(self,name,age):
          self.name = name
          self.age = age

     def myfunc(self):
         print("Hello my name is " + self.name)

p1 = Person("John",36)
del p1
print(p1)

# Table
class Table:
    def __init__(self):
        self.num = 0
    def ab(self):
        self.num=int(input("Enter any number : "))
        for i in range(1,11,1):
            print(f"{self.num} x {i} = {self.num*i}")

t1=Table()
t1.ab()

# ADD
class add:
    def __init__(self):
        self.num1 = 0
        self.num2 = 0
    def ad(self):
        self.num1=int(input("Enter any number: "))
        self.num2=int(input("Enter any number: "))
    def bd(self):
        print(self.num1 + self.num2)

a1=add()
a1.ad()
a1.bd()