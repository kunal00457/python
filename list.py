# List
fruits=["apple","banana","cherry","pineapple","gauva","watermelon"]
print(fruits)
print(type(fruits))

print(fruits[0])
print(fruits[-1])
print(fruits[3])

print(fruits[1:5])
print(fruits[1:])
print(fruits[:5])

print(len(fruits))

fruits[2]="mango"
print(fruits)

if "mango" in fruits:
    print("Found")
else:
    print("Not found")

for f in fruits:
    print(f)

# List Methods 

fruits.insert(3,"orange")
print(fruits)

fruits.append("banana")
print(fruits)

fruits.remove("apple")
print(fruits)

print(fruits.count("banana"))

fruits.pop()
print(fruits)

fruits.pop(4)
print(fruits)

# fruits.clear()
# print(fruits)

fruits.sort()
print(fruits)

fruits.sort(reverse=True)
print(fruits)

fruits.reverse()
print(fruits)

# del fruits
# print(fruits)

print(fruits.count("banana"))

l1=[1,2,3,4]
l2=[11,12,13,14]
l3=l1+l2
print(l3)

print(fruits.index("mango"))

f_copy=fruits.copy()
print(f_copy)
print(fruits)

l1=[234,324,423,2342,545,345,234]
sum=0
for i in l1:
    sum+=i
print("Sum of the number in l1: ",sum)

l1=[234,324,423,2342,545,345,234]
for i in l1:
    if(i % 2 == 0):
        print("Even no in list: ",i)
    else:
        print("Odd no in list: ",i)

l1=[234,324,423,2342,545,345,234]
for i in l1:
    for j in range(1,11):
        print(f"{i} x {j} = {i*j}")
    print()

l1=[2,4,6,3,5,8,9]
for i in l1:
    fact=1
    for j in range(1,i+1):
        fact*=j
    print(f"Factorial of {i} = {fact}")
    print()

l1=[234,324,423,2342,545,345,236]
ev=0
od=0
for i in l1:
    if(i % 2 == 0):
        ev+=1
        print("Even no in list: ",ev)
    else:
        od+=1
        print("Odd no in list: ",od)

"""
1. insert at any index
2. delete from end
3. add at the end
4. clear
5. view
6. sort  ASC/DESC
7. exit
"""

l1=[21,323,435,543]
print("--------------------")
print("\t LIST\t")
print("--------------------")
print("Press 1 to Insert at any index")
print("Press 2 to Delete from end")
print("Press 3 to Add at the end")
print("Press 4 to Clear")
print("Press 5 to Display")
print("Press 6 to Sort ASC/DESC")
print("Press 7 to Exit")
while(True):
    choice=int(input("Enter your choice: "))
    if choice == 1:
        idx=int(input("Enter an index: "))
        itm=input("Enter anything: ")
        l1.insert(idx,itm)
    elif choice == 2:
        l1.pop()        
    elif choice == 3:
        app=input("Enter anything: ")
        l1.append(app)
    elif choice == 4: 
        l1.clear()  
    elif choice == 5:
        for i in l1:
            print(i)            
    elif choice == 6:
        l1.sort()
    elif choice == 7:
        print("Exit")
    else:
        print("Invalid")
        break 
