n= lambda x: x*2
print(n(5))

n= lambda x,y: x+y
print(n(5,3))

numbers=[55,88,3,4,66,533,5,90,87,12,36,43,66]
is_filtered=list(filter(lambda x: x%2 == 0,numbers))
print(is_filtered)

num=[32,45,34,67,237,5683,456,231,4343,543,342,47]
is_filtered=list(filter(lambda x: x%2 == 1 and x > 500,num))
print(is_filtered)

name=["Alice","Jack","Jill","Tim","Anna","Amy"]
is_filtered=list(filter(lambda x: x.startswith('A'),name))
print(is_filtered)

name=["Alice","Jack","Jill","Tim","Anna","Amy"]
is_filtered=list(filter(lambda x: len(x) >3 ,name))
print(is_filtered)

marks=[87,34,56,76,23,98,43]
def grade(marks):
    if marks >= 90 and marks <= 100:
        return 'A+'
    elif marks >= 80 and marks <= 90:
        return 'B+'
    elif marks >= 70 and marks <= 80:
        return 'C+'
    else:
        return 'Fail'
    
grades=map(grade,marks)
print("Exam Marks: ",marks)
print("Grades: ",list(grades))
