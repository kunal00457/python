# "Loops":

# 1)for loop
for i in range(0,10,1):
    print(i,end=" ")
print()

for i in range(0,10):
    print(i,end=" ")
print()

for i in range(1,10,2):
    print(i,end=" ")
print()

for i in range(0,10,2):
    print(i,end=" ")
print()

for i in range(10,0,-1):
    print(i,end=" ")
print()
print('-----------------------------------')

# Odd number between 60 to 85.
i=65
while i<=80:
    if(i%2!=0):
        print(i)
    i += 19
print('-----------------------------------')

# Prime number
count=0
num=int(input('Enter any number: '))
for i in range(1,num+1,1):
    if(num%i==0):
        count+=1
if(count==2):
    print('The number is prime')
else:
    print('The number is composite')
print('-----------------------------------')

#while loop prime number
count=0
num=int(input('Enter any number: '))
i=1
while(i<num+1):
    if(num%i==0):
        count+=1
    i+=1
if(count==2):
    print('The number is prime')
else:
    print('The number is composite')
print('-----------------------------------')

# Table
tab=int(input('Enter any number: '))
for i in range(1,11,1):
    print(tab,('x'),i,('='),tab*i)
print('-----------------------------------')

#while loop table
tab=int(input('Enter any number: '))
i=1
while(i<=10):
    print(tab,('x'),i,('='),tab*i)
    i+=1
print('-----------------------------------')

#Factorial
sum=6
fact=5
for i in range(1,sum,1):
    fact+=i
    print(('x'),i,end=" ")
print(('='),fact)
print('-----------------------------------')

#while loop factorial
sum=6
fact=5
i=1
while(i<sum):
    fact+=i
    print(('x'),i,end=" ")
    i+=1
print(('='),fact)
print('-----------------------------------')

#Nested loop
for i in range(1,4):
    for j in range(1,10):
        print('x',end=" ")
    print()
print('-----------------------------------')

for i in range(1,6):
    for j in range(1,i+1):
        print('x',end=" ")
    print()
print('-----------------------------------')

for i in range(1,6):
    for j in range(1,i+1):
        print(i,end=" ")
    print()
print('-----------------------------------')

for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    j+=1
    print()
print('-----------------------------------')

for j in range(1,i):
    for i in range(1,6):
        print(j*i,end=" ")
    j+=1
    i+=1
    print()
print('-----------------------------------')

a=1
for i in range(1,6):
    for j in range(1,i+1):
        print(a,end=" ")
        a+=1
    print()
print('-----------------------------------')

for i in range(1,6):
    for j in range(1,6-i):
        print('x',end=" ")
    print()
print('-----------------------------------')

for i in range(1,6):
    for j in range(1,6-i):
        print(j,end=" ")
    print()
print('-----------------------------------')

for i in range(1,6):
    for j in range(1,6-i):
        print(i,end=" ")
    print()
print('-----------------------------------')

for i in range(1,6):
    for j in range(1,6-i):
        print(" ",end=" ")
    for j in range(1,i+1):
        i+=1
        print('x',end=" ")
    print()
print('-----------------------------------')

for i in range(1,6):
    for j in range(1,6-i):
        print(" ",end=" ")
    for j in range(1,i+1):
        i+=1
        print(j,end=" ")
    print()
print('-----------------------------------')

for i in range(1,6):
    for j in range(1,6-i):
        print(" ",end=" ")
    for j in range(1,(2*i-1)+1):
        i+=1
        print(j,end=" ")
    print()

print('-----------------------------------')

for i in range(1,6):
    for j in range(1,6-i):
        print(" ",end=" ")
    for j in range(1,(2*i-1)+1):
        if( j==1 or j==(2*i-1) or i==5):
            j+=1
            print("x",end=" ")
        else:
            print(" ",end=" ")
    print()
print('-----------------------------------')

#   *               *
#   *   *       *   *
#   *       *       *
#   *   *       *   *  
#   *               *

for i in range(1,10):
    for j in range(1,10):
        if j == 1 or j == 9 or i == j or i == 9-j+1:
            print("x",end = " ")
        else:
            print(" ",end=" ")
    print()

print("---------------------------------")

l1=[234,324,456,423,660,2342,545,345,234,720]
for i in l1:
    if(i % 6 ==0 and i % 12 == 0):
        print(" The number is multiple of 6 and 12: ",i)
    else:
        print(" The number is not muitple of 6 and 12: ",i)