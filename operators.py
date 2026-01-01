x,y=23,45
# Arthmetic operators
print("Add :",x+y)
print("Sub :",x-y)
print("Product :",x*y)
print("Div :",x/y)
print("Mod :",x%y)
print("Floor Division :",x//y)
print("Power :",x**y)
print("-------------")
# comparision operators
print(x<y)
print(x>y)
print(x<=y)
print(x>=y)
print(x==y)
print(x!=y)
print("-------------")
# logical operators
print((x<y) and (x==23) and (y>35))
print((x>y) or (x==23) or (y<45))
print(not (x<y))
print("-------------")
# Assingment operators
print(x," ",y)
x+=y
print(x," ",y)
x-=y
print(x," ",y)
x*=y
print(x," ",y)
x/=y
print(x," ",y)
x%=y
print(x," ",y)
x//=y
print(x," ",y)
x**=y
print(x," ",y)
print("-------------")
# membership operators
nm="Kunal"
print('a' in nm)
print('A' in nm)
print('K' not in nm)
print('l' not in nm)