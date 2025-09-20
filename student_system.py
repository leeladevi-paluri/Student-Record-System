# Student Record Management System (Simple Version)

# List to store student records
students = []

# Function to add student
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")
    students.append({"roll": roll, "name": name, "marks": marks})
    print("✅ Student added successfully!\n")

# Function to view all students
def view_students():
    if not students:
        print("No records found.\n")
    else:
        print("\n--- Student Records ---")
        for s in students:
            print(f"Roll: {s['roll']} | Name: {s['name']} | Marks: {s['marks']}")
        print()

# Function to search for a student
def search_student():
    roll = input("Enter Roll Number to search: ")
    for s in students:
        if s["roll"] == roll:
            print(f"Found → Roll: {s['roll']} | Name: {s['name']} | Marks: {s['marks']}\n")
            return
    print("❌ Student not found.\n")

# Main menu loop
while True:
    print("===== Student Record Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Exit")
    
    choice = input("Enter choice (1-4): ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Exiting... Bye!")
        break
    else:
        print("Invalid choice. Try again.\n")