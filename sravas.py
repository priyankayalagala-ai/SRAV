print("Student Personal Information")

name=input("Enter Student Full Name:")
age=int(input("Enter Age Of Student:"))
mobile=input("Enter Student Mobile Number:")
email=input("Enter Student Email_id:")
department=input("Enter Student Department:")
roll_no=input("Enter Student_Roll_no:")
city=input("Enter Student City:")


print("\n====Student_Marks====")
python=int(float(input("Enter python marks:")))
java=int(float(input("Enter java marks:")))
database=int(float(input("Enter database marks:")))
datascience=int(float(input("Enter datascience marks:")))
web=int(float(input("Enter web marks:")))

print()
total = python + java + database + datascience + web
average = total / 5

if python < 35 or java <35 or database <35 or datascience <35 or web <35:
    result="FAIL"
    grade="FAIL"
else:
    result="PASS"
    if average >=75:
        grade="DISTINCTION"
    elif average >=60:
        grade="FIRST_CLASS"
    elif average >=50:
        grade="SECOND_CLASS"
    else:
        grade="PASS"

        
print("\n=====RESULT=====")
print("Total Marks:", total)
print("Average:", average)
print("Result:", result)
print("Grade:", grade)