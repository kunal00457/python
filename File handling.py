sum=0
while True:
    a=int(input("Enter any number: "))
    if a == 0:
        break
    elif a%2 == 0:
        sum+=a
        print("Add:",sum)
    else:
        print("Invalid Number")


f= open("mode1.txt","r")
# f.write(f"\nHow are you")
print(f.read())
f.close()

import os
if os.path.exists("mode.txt"):
    os.remove("mode.txt")
else:
    print("File Doesn't exist")

# create file
f=open("My_File.txt","x")

#create a file if it does not exist otherwise it will show error if it exist
f=open("My_File","x")

#open and rewrite content in file
f=open("My_File.txt","w")
f.write("This file has content")
f.close()

#Open and read the file
f=open("My_File.txt","r")
print(f.read())

#Append the content
f=open("My_File.txt","a")
f.write("\nContent has been deleted")
f.close()

f=open("My_File.txt","a")
count=0
num=int(input("Enter any number: "))
for i in range(1,num+1,1):
    if(num%i==0):
        count+=1
if(count==2):
    f.write("\nThe number is Prime.")
else:
    f.write("\nThe number is composite")
f.close()