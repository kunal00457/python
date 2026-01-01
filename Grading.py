Math=int(input("Entrer marks for math: "))
Sci=int(input("Entrer marks for sci: "))
His=int(input("Entrer marks for his: "))
Geo=int(input("Entrer marks for geo: "))
Eng=int(input("Entrer marks for eng: "))

print('\t   Subs   \t Marks')
print('\t--------------------------')
print('\t   Math   \t ',Math)
print('\t   Sci    \t ',Sci)
print('\t   His    \t ',His)
print('\t   Geo    \t ',Geo)
print('\t   Eng    \t ',Eng)
print('\t--------------------------')

Total=Math+Sci+His+Geo+Eng
print('\tTotal marks:',Total)
avg=Total/5               
print('\t--------------------------')

if(avg>90):
    print('The result is Grade A+.')
    print("Pass.")
elif(avg>80):
    print('The result is Grade A.')
    print("Pass.")
elif(avg>70):
    print('The result is Grade B.')
    print("Pass.")
elif(avg>60):
    print('The result is Grade C.')
    print("Pass.")
elif(avg>50):
    print('The result is Grade D.')
    print("Pass.")
elif(avg>40):
    print('The result is Grade E.')
    print("Pass.")
else:
    print('The result is Grade F.')
    print("Failed.")