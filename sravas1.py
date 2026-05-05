print("*** Student Attendance and Exam Eligibility ***")

name = input("Enter Student Name: ")
total_days = int(input("Enter Total Working Days: "))
attended_days = int(input("Enter Number of Days Attended: "))

attendance_percentage = (attended_days / total_days) * 100

if attendance_percentage >= 75:
    status = "Eligible"

elif 65 <= attendance_percentage < 75:
    print("Exam Eligibility: Permission Required")
    medical = input("Whether a medical certificate is submitted (Yes/No): ")
    
    if medical.lower() == "yes":
        status = "Permission Required"
    else:
        status = "Not Eligible"

else:
    status = "The student is not eligible for exams under any condition."

print("\nStudent Full Name:", name)
print("Total Working Days:", total_days)
print("Attended Days:", attended_days)
print(f"Attendance Percentage: {attendance_percentage:.2f} %")
print("Exam Eligibility:", status)