

from student_managemen.storage import load_students, save_students
from student_managemen.exceptions import StudentManagementError


def show_menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Show Top Students")
    print("7. Save and Exit")


def main():

    try:
        manager = load_students()
    except (ValueError, OSError) as error:
        print("Database loading error:", error)
        manager = None

    if manager is None:
        return

    while True:

        show_menu()
        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":

                sid = input("Student ID: ").strip()
                name = input("Student Name: ").strip()
                age = int(input("Age: "))
                course = input("Course: ").strip()
                marks = float(input("Marks: "))

                topic = input("Research Topic (optional): ").strip()

                student = manager.add_student(
                    sid, name, age, course, marks,
                    topic or None
                )

                print("\nStudent Added Successfully!")
                print(student)

            elif choice == "2":

                if len(manager) == 0:
                    print("No student records found.")
                else:
                    for student in manager:
                        print(student)

            elif choice == "3":

                keyword = input("Enter ID, name or course: ").strip()

                results = list(manager.search(keyword))

                if results:
                    for student in results:
                        print(student)
                else:
                    print("No matching students found.")

            elif choice == "4":

                sid = input("Enter Student ID: ").strip()
                marks = float(input("Enter New Marks: "))

                student = manager.update_marks(sid, marks)

                print("Marks Updated Successfully!")
                print(student)

            elif choice == "5":

                sid = input("Enter Student ID: ").strip()

                manager.remove_student(sid)

                print("Student Deleted Successfully!")

            elif choice == "6":

                students = manager.top_students()

                if not students:
                    print("No student records found.")
                else:
                    for student in students:
                        print(student)

            elif choice == "7":

                save_students(manager)

                print("Data Saved Successfully!")
                print("Thank You!")
                break

            else:
                print("Invalid Choice! Try Again.")

        except (ValueError, StudentManagementError) as error:
            print("Error:", error)

        except KeyboardInterrupt:
            print("\nOperation cancelled.")


if __name__ == "__main__":
    main()
