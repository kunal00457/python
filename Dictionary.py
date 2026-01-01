my_dict={
    "name": "Kunal",
    "age": 22,
    "marks": 97,
    "city":"Samrala"
}

print(my_dict)
print(type(my_dict))

print(my_dict["age"])
my_dict["marks"]=99
print(my_dict)

my_dict["grade"]="A"
print(my_dict)

# Dictionary Methods
del my_dict["age"]
print(my_dict)

age=my_dict.pop("age")
print(age)
print(my_dict)

key,value=my_dict.popitem()
print(f"{key} : {value}")
print(my_dict)

if "marks" in my_dict:
    print(my_dict["marks"])
else:
    print("Not Found")

for key in my_dict:
    print(key)

for value in my_dict.values():
    print(value)

for key,value in my_dict.items():
    print(f"{key} = {value}")

print(my_dict.get("name"))

my_copy=my_dict.copy()
print(my_copy)


for key in my_dict:
    print(f"{key}",end=" ")
print()
for value in my_dict.values():
    print(f"{value}",end=" ")
print()

my_dict={
    "name": "Kunal",
    "age": 22,
    "marks": 97,
    "city":"Samrala"
}
print("----------------")
print("\t SETS \t")
print("----------------")
print("Press 1 to add")
print("Press 2 to delete")
print("Press 3 to type")
print("Press 4 to exit")
while(True):
    choice=int(input("Enter your choice: "))
    if choice==1:
        k=input("Enter key: ")
        v=input("Enter value: ")
        my_dict[k]=v
        print(my_dict)
    elif choice==2:
        k=input("Enter key: ")
        del my_dict[k]
        print(my_dict)
    elif choice==3:
        print(type(my_dict))
    else:
        print("Exit")
        break
print(my_dict)