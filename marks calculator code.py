print("marks calculator")
name=input("enter student name")
m1=int(input("enter mark 1:"))
m2=int(input("enter mark 2:"))
m3=int(input("enter mark 3:"))
m4=int(input("enter mark 4:"))
m5=int(input("enter mark 5:"))
total=m1+m2+m3+m4+m5
average=total/5
percentage=(total/500)*100
if percentage >=90:
    grade = "A+"
elif percentage >=75:
    grade = "A"
elif percentage >=60:
    grade = "B"
elif percentage >=50:
    grade = "c"
else:
    grade="fail"
print("\nresult")
print("name:")
print("total marks:",total)
print("average:",average)
print("percentage:",percentage)
print("grade:",grade)
