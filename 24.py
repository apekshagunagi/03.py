
input("enter student name:")
USN=input("enter Student USN:")
course1=input("enter the first cousre")
course2=input("enter the second cousre")
course3=input("enter the third cousre")
marks1=int(input("its respective marks1"))
marks2=int(input("its respective marks2"))
marks3=int(input("its respective marks3"))
total=marks1+marks2+marks3
avg=total/3
print("name:",name)
print("USN:",USN)
print("**-----------**")
print(course1,"\t\t",marks1)
print(course2,"\t\t",marks2)
print(course3,"\t\t",marks3)
print("your avg score is:",avg)
print("your total scoreis:",total)