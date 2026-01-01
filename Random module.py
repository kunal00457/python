# Python program for generating Random float number

import random
num=random.random()
print(num)
print('------------------')

# Python program for generating a random integer

num = random.randint(1,500)
print(num)
print('------------------')

# To generate value between a specific range

num = random.randrange(1,10)
print(num)
num = random.randrange(1,10,2)
print(num)
print('------------------')

# To select a random element

import random
random_s = random.choice('Random Module') #a string
print( random_s )
random_1= random.choice([23,54,765,87,45,234]) #a list
print( random_1 )
random_2= random.choice((12,64,23,54,34)) #a tuple
print(random_2)
print('------------------')

# To shuffle elements in the list

list1=[34,23,65,86,27,43]
random.shuffle( list1 )
print( list1 )
random.shuffle( list1 )
print( list1 )
print('------------------')

# Table of random float number
import random
num=random.random()
for i in range (1,11,1):
    print(num,('x'),i,('='),num*i)
print('------------------')

# FInd wheter the random float number is odd or even
num=random.random()
if(num %2 != 0):
    print(num)
    print("The number is odd")
else:
    print(num)
    print("The number is even")
print('------------------')

# Armstron number
import random
num = random.randint(50,1000)
temp = num
sum = 0
print( num )
while(num > 0):
    r = num % 10
    sum += (r*r*r)
    num = int(num/10)
if(temp == sum):
    print("Number is Armstrong")
else:
    print("Number is not armstrong")