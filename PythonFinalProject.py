students = []

def add_student():
    print("\nADD NEW STUDENT")

    student = {
        "Student ID": input("Enter Student ID: "),
        "First Name": input("Enter First Name: "),
        "Last Name": input("Enter Last Name: "),
        "Age": input("Enter Age: "),
        "Grade": input("Enter Grade Level: "),
        "Email": input("Enter Email Address: "),
        "GPA": input("Enter GPA: ")
    }

    students.append(student)

    print("\nStudent is now added")

def display_students():
    if len(students) == 0:
        print("\nNo students in the database.")
        return

    print("\nSTUDENT DATABASE")

    for student in students:
        print("\n-------------------------")
        for field, value in student.items():
            print(field + ":", value)

def edit_student():
    student_id = input("\nEnter Student ID to edit: ")

    for student in students:
        if student["Student ID"] == student_id:

            print("\nStudent found")

            fields = list(student.keys())

            for i, field in enumerate(fields):
                print(i + 1, field)

            while True:
                try:
                    choice = int(input("\nSelect field to edit: "))
                    if 1 <= choice <= len(fields):
                        field = fields[choice - 1]

                        new_value = input("Enter new information: ")

                        student[field] = new_value

                        print("\nStudent record is now updated")

                        return
                    else:
                        print("\nInvalid selection, please select an integer between 1 and 7.")
                except ValueError:
                    print("\nInvalid selection, please select an integer between 1 and 7.")

    print("\nStudent not found.")

def main():
    while True:
        print("\nSTUDENT DATABASE MENU")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Edit Student")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            edit_student()

        elif choice == "4":
            print("\nExiting Student Database.")
            break

        else:
            print("\nInvalid choice. Try again.")


main()
