def even(number):
    return number%2== 0

numbers=[55,88,3,4,66,533,5,90,87,12,36,43,66]
is_filtered=list(filter(even,numbers))
print(is_filtered)

num=[32,45,34,67,237,5683,456,231,4343,543,342,47]

def prime(num):
    count=0
    for i in range(1,num+1,1):
        if(num%i==0):
            count+=1
    if(count>2):
        return num

is_filtered=list(filter(prime,num))
print(is_filtered)

def odd(num):
    return num%2 == 1 and num > 500

is_filtered=list(filter(odd,num))
print(is_filtered)

name=["Alice","Jack","Jill","Tim","Anna","Amy"]
def ft(names):
    return names.startswith('A')
is_filtered=list(filter(ft,name))
print(is_filtered)

name=["Alice","Jack","Jill","Tim","Anna","Amy"]
def ft(names):
    return len(names) >=4
is_filtered=list(filter(ft,name))
print(is_filtered)

def odd(number):
    return number % 2 != 0

number = [55, 88, 3, 4, 66, 5683, 456, 533, 5, 90, 87, 12, 36, 43, 66]
is_filtered = list(filter(odd, number))
print(is_filtered) 