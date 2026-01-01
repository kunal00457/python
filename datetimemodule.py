#Date time
import datetime
x = datetime.datetime.now()
print(x)

#Return year and name of weekday
print(x.year)
print(x.strftime('%a')) # weekday short version 'wed'
print(x.strftime('%A')) #weekday full verssion 'wednesday'

print(x.strftime('%b')) # month short version 'dec'
print(x.strftime('%B')) # motnh full verssion 'december'

print(x.strftime('%y')) # year short version '24'
print(x.strftime('%Y')) # year full verssion '2024'

print(x.strftime('%H')) # 24 hour format '00-23 17'
print(x.strftime('%I')) # 12 hour format '00-12 05'
print(x.strftime('%p')) # %p 'AM/PM' PM
print(x.strftime('%M')) # %M Minute '00-59' 41
print(x.strftime('%S')) # %S Second '00-59' 08