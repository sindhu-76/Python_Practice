# Student Report Generator
# Python Dictionaries and Nested Dictionaries

# 1. Collect student information

student = {}
student['name'] = input("Enter student name: ")
student['age'] = int(input("Enter student age: "))

# 2. Create a nested dictionary for subjects

student['subjects'] = {}

n = int(input("Enter number of subjects: "))

for i in range(n):
    print("\nSubject", i + 1)
    subject = input("Enter subject name: ")
    marks = int(input("Enter subject marks: "))
    student['subjects'][subject] = marks


# 3. Calculate average marks

def avg_marks(subjects):
    total = 0

    for subject, marks in subjects.items():
        total += marks

    average = total / len(subjects)
    return average


# 4. Display subject-wise results

def status(subjects):
    for subject, marks in subjects.items():
        if marks >= 25:
            print(subject, ":", marks, "- Pass")
        else:
            print(subject, ":", marks, "- Fail")


# 5. Display student report

print("\n========== STUDENT REPORT ==========")

print("Student Name:", student['name'])
print("Age:", student['age'])
print("Number of Subjects:", len(student['subjects']))

print("\n----- Subject-wise Results -----")

status(student['subjects'])

average = avg_marks(student['subjects'])

print("\nAverage Marks:", round(average, 2))

print("====================================")