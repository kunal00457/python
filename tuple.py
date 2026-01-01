my_tuple=("Hello","How","Are","You","What","Is","Wrong","How")

print(my_tuple)
print(type(my_tuple))

print(my_tuple[0])
print(my_tuple[-1])
print(my_tuple[4])

print(my_tuple[2:5])
print(my_tuple[2:])
print(my_tuple[:5])

# my_tuple[1]="Kunal"
# print(my_tuple)
for i in my_tuple:
    print(i)

if "Hello" in my_tuple:
    print("Present")
else:
    print("Not Present")

print(len(my_tuple))

l1=(23,34,45,56,67,78,89)
print(min(l1))
print(max(l1))
print(sum(l1))

print(l1.count(55))
print(l1.index(56))

print(len(l1))