# Student Grade Calculator

# String
student_name = input("Enter student name: ")

# List - store marks of 5 subjects
marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)

# Tuple - subject names
subjects = ("Python", "Java", "SQL", "Linux", "Cloud")

# Dictionary - store subject and marks
student_marks = {}

for i in range(5):
    student_marks[subjects[i]] = marks[i]

# Set - store unique grades
grade_set = set()

# Calculate total
total = sum(marks)

# Calculate percentage
percentage = total / 5

# Determine grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

grade_set.add(grade)

# Display result
print("\n========== STUDENT RESULT ==========")

print("Student Name:", student_name)

print("\nSubject Marks:")

for subject, mark in student_marks.items():
    print(subject, ":", mark)

print("\nTotal Marks:", total)
print("Percentage:", percentage, "%")
print("Grade:", grade)

print("Unique Grades:", grade_set)

print("====================================")