
students = []

def add_student():
    try:
        roll = int(input("Enter Roll Number: "))

        for student in students:
            if student["roll"] == roll:
                print("Roll number already exists!")
                return

        name = input("Enter Student Name: ")
        marks = []

        for i in range(3):
            mark = float(input(f"Enter subject {i + 1} marks: "))

            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100!")
                return

            marks.append(mark)

        student = {
            "roll": roll,
            "name": name,
            "marks": marks
        }

        students.append(student)
        print("Student added successfully!")

    except ValueError:
        print("Please enter valid details!")


def view_students():
    if not students:
        print("No student records found!")
        return

    for student in students:
        print(student)


def search_student():
    try:
        roll = int(input("Enter Roll Number: "))

        for student in students:
            if student["roll"] == roll:
                print("Student Found:", student)
                return

        print("Student not found!")

    except ValueError:
        print("Invalid roll number!")


def calculate_result():
    try:
        roll = int(input("Enter Roll Number: "))

        for student in students:
            if student["roll"] == roll:
                total = sum(student["marks"])
                average = total / len(student["marks"])

                if average >= 90:
                    grade = "A"
                elif average >= 75:
                    grade = "B"
                elif average >= 60:
                    grade = "C"
                else:
                    grade = "Fail"

                print("Name:", student["name"])
                print("Total:", total)
                print("Average:", average)
                print("Grade:", grade)
                return

        print("Student not found!")

    except ValueError:
        print("Invalid roll number!")


def update_marks():
    try:
        roll = int(input("Enter Roll Number: "))

        for student in students:
            if student["roll"] == roll:
                marks = []

                for i in range(3):
                    mark = float(input(f"Enter new subject {i + 1} marks: "))

                    if mark < 0 or mark > 100:
                        print("Marks must be between 0 and 100!")
                        return

                    marks.append(mark)

                student["marks"] = marks
                print("Marks updated successfully!")
                return

        print("Student not found!")

    except ValueError:
        print("Invalid input!")


def delete_student():
    try:
        roll = int(input("Enter Roll Number: "))

        for student in students:
            if student["roll"] == roll:
                students.remove(student)
                print("Congeats Student deleted successfully!")
                return

        print("Student not found!")

    except ValueError:
        print("Invalid roll number!")


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Calculate Result")
    print("5. Update Marks")
    print("6. Delete Student")
    print("7. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            calculate_result()
        elif choice == 5:
            update_marks()
        elif choice == 6:
            delete_student()
        elif choice == 7:
            print("Program Closed!")
            break
        else:
            print("Invalid choice!")

    except ValueError:
        print("Enter a valid menu choice for continue!")
