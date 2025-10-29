# Student Grades Management using Tuples

# Tuple storing student names and their grades
students = ("Alice", "Bob", "Charlie", "David")
grades = (85, 92, 78, 90)

# Function to display all students and grades
def display_grades():
    print("\n📋 Student Grades:")
    for i in range(len(students)):
        print(f"{students[i]}: {grades[i]}")

# Function to display statistics
def grade_statistics():
    print("\n📊 Statistics:")
    print(f"Highest Grade: {max(grades)}")
    print(f"Lowest Grade: {min(grades)}")
    print(f"Average Grade: {sum(grades) / len(grades):.2f}")

# Function to access a student's grade by name
def student_grade(name):
    if name in students:
        index = students.index(name)
        print(f"\n{name}'s Grade: {grades[index]}")
    else:
        print(f"\n{name} not found in the student list.")

# ---------------- Example Usage ----------------
display_grades()
grade_statistics()
student_grade("Charlie")
student_grade("Eve")  # Not in the list
