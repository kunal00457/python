"""my_set={"apple","cherry","mango","orange",True,"banana","pinapple",1,"pomegrante","gauva",0,"orange","cherry",False}
thisset={12,34,45,656,76}
print(my_set)
print(type(my_set))

print(len(my_set))

if "cherry" in my_set:
    print("Found")
else:
    print("Not Found")

for i in my_set:
    print(i)


# Methods
my_set.add("coconut")
print(my_set)

# my_set.clear()
# print(my_set)

my_set.pop()
print(my_set)

my_set.update(thisset)
print(my_set)

my_set.union(thisset)
print(my_set)

my_set.remove("cherry")
print(my_set)

my_set.discard("cherry")
print(my_set)

#del my_set
#print(my_set)"""

myset={"apple","cherry","mango","orange","banana"}
print("----------------")
print("\t SETS \t")
print("----------------")
print("Press 1 to add")
print("Press 2 to discard")
print("Press 3 to length")
print("Press 4 to clear")
print("Press 5 to exit")
while(True):
    choice=int(input("Enter your choice: "))
    if choice==1:
        ad=input("Enter any thing: ")
        myset.add(ad)
    elif choice==2:
        dis=input("Enter any thing: ")
        myset.discard(dis)
    elif choice==3:
        myset.len()
        print(len(myset))
    elif choice==4:
        myset.clear()
    else:
        print("Exit")
        break
print(myset)