name = input ("Enter your name: ")
n = int(input("Enter the number of subjects: "))
total = 0
for i in range(1, n+1):
    marks = float(input(f"Enter marks for subject{i}:"))
    total += marks
percentage = total/n
if percentage >= 90:
    grade = "A"
    performance = "Excellent"
elif percentage >= 80:
    grade = "B"
    performance =  "Very good"
elif percentage >= 70:
    grade = "C"
    performance = "Good"
elif percentage >= 60:
    grade = "D"
    performance = "Average"
else:
    grade = "F"
    performance = "Fail"

print("\n------Academic Performance------")
print("Student name:", name)
print("Total marks:", total)
print("Percentage:", percentage, "%")
print("Grade:", grade)
print("Performance:", performance)