str = input("Enter any string: ")
c = 0

for i in range(0, len(str)-1):
    ch = str[i].lower()
    if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
        c += 1
        print(ch)
print(f"Count of vowels: {c}")