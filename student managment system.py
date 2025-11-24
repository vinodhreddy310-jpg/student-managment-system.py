
students = {}        # Dictionary: {roll_no: {"name": "", "course": ""}}
courses = set()      # Set: stores unique courses

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Roll Number")
    print("4. Remove Student")
    print("5. View Unique Courses")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # 1. Add Student
    if choice == "1":
        roll = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        course = input("Enter Course Name: ")

        # Add student to dictionary
        students[roll] = {"name": name, "course": course}

        # Add course to set
        courses.add(course)

        print("✔ Student added successfully!")

    # 2. View All Students
    elif choice == "2":
        if not students:
            print("No students found.")
        else:
            print("\n--- All Students ---")
            for roll, info in students.items():
                print(f"Roll: {roll}, Name: {info['name']}, Course: {info['course']}")

    # 3. Search Student
    elif choice == "3":
        roll = input("Enter Roll Number to search: ")
        if roll in students:
            print("Student Found:")
            print(f"Name: {students[roll]['name']}")
            print(f"Course: {students[roll]['course']}")
        else:
            print("Student not found.")

    # 4. Remove Student
    elif choice == "4":
        roll = input("Enter Roll Number to remove: ")
        if roll in students:
            removed_course = students[roll]["course"]
            del students[roll]
            print("✔ Student removed successfully!")

            # Rebuild course set (because deleting may remove last student of that course)
            courses = {info["course"] for info in students.values()}
        else:
            print(" Roll number not found.")

    # 5. View Unique Courses
    elif choice == "5":
        if not courses:
            print("No courses found.")
        else:
            print("Unique Courses:", courses)

    # 6. Exit
    elif choice == "6":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice. Enter 1–6.")
