# Student Grade Evaluation Program

# Accept marks from the user
marks = int(input("Enter the marks of the student: "))

# Determine grade based on marks
if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 40:
    grade = "D"
else:
    grade = "Fail"

print("Grade:", grade)
