# ---------------- STUDENT MANAGEMENT SYSTEM ----------------

# Initialize an empty list to store student names
students = []

# Function to add a new student
def add_student():
    name = input("Enter Student Name: ")
    students.append(name)
    print(f"Student '{name}' added successfully!")

# Function to remove a student
def remove_student():
    name = input("Enter Student Name to Remove: ")
    if name in students:
        students.remove(name)
        print(f"Student '{name}' removed successfully!")
    else:
        print("Student not found!")

# Function to update a student's name
def update_student():
    old_name = input("Enter Existing Student Name: ")
    if old_name in students:
        new_name = input("Enter New Name: ")
        index = students.index(old_name)
        students[index] = new_name
        print(f"Student name updated from '{old_name}' to '{new_name}'")
    else:
        print("Student not found!")

# Function to display all students
def show_students():
    if not students:
        print("No students found!")
    else:
        print("Student List:")
        for i, name in enumerate(students, start=1):
            print(f"{i}. {name}")

# ---------------- MENU-DRIVEN PROGRAM ----------------
while True:
    print("\n--- STUDENT MANAGEMENT SYSTEM ---")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Update Student Name")
    print("4. Show All Students")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        add_student()
    elif choice == '2':
        remove_student()
    elif choice == '3':
        update_student()
    elif choice == '4':
        show_students()
    elif choice == '5':
        print("Exiting Student Management System. Goodbye!")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 5.")
