students = {}

def add_student():
    roll = input("Roll No: ")
    name = input("Name: ")
    marks = float(input("Marks: "))
    students[roll] = {"name": name, "marks": marks}
    print("Student added")

def view_students():
    if not students:
        print("No records")
        return
    for roll, data in students.items():
        print(roll, data["name"], data["marks"])

def update_student():
    roll = input("Roll No to update: ")
    if roll in students:
        students[roll]["name"] = input("New Name: ")
        students[roll]["marks"] = float(input("New Marks: "))
        print("Updated")
    else:
        print("Student not found")

def delete_student():
    roll = input("Roll No to delete: ")
    if roll in students:
        del students[roll]
        print("Deleted")
    else:
        print("Student not found")

while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice")