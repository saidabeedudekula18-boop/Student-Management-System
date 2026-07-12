students =[]
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Student Name: ")
        roll = input("Enter Roll Number: ")

        student = {
            "Name": name,
            "Roll": roll
        }

        students.append(student)
        print("✅ Student Added Successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No studentd found.")
        else:
            print("\n student List:")
            for student in students:
                print(f"Name: {student['Name']}, Roll: {student['Roll']}")
    
    elif choice == "3":
        roll = input("Enter Roll Number to search: ")

        found = False

        for student in students:
            if student["Roll"] == roll:
                print("\n Student Found!")
                print(f"Name: {student['Name']}")
                print(f"Roll: {student['Roll']}")
                found = True
                break
        if not found:
            print("Student Not Found!")
    
    elif choice == "4":
        roll = input("Enter Roll Number to Update: ")

        found = False

        for student in students:
            if student["Roll"] == roll:
               new_name = input("Enter New Name: ")
               student["Name"] = new_name
               print("✅ Student Updated Successfully!")
               found = True
               break

        if not found:
           print("❌ Student Not Found!")
    
    elif choice == "5":
        roll = input("Enter Roll Number to Delete: ")

        found = False

        for student in students:
           if student["Roll"] == roll:
              students.remove(student)
              print("✅ Student Deleted Successfully!")
              found = True
              break

        if not found:
           print("❌ Student Not Found!")
        
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid choice")