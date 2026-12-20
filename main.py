print("Welcome to the Student Data Organizer!")

menu = '''
Select an Option: 
1. Add Student
2. Display All Students
3. Update Students Information
4. Delete Student
5. Display Subjects Offered
6. Exit 
'''
options='''
--- Update Student Informaion ---
Press 1 to update students name
Press 2 to update Grade
Press 3 to update subject 
Press 4 to Main menu
'''
while True:
    print(menu)

    choice = int(input("Enter your choice: "))


    if choice == 1:
        print("\nEnter student details:")

        id = int(input("Student ID: "))
        name = input("Name: ")
        age = int(input("Age: "))
        grade = input("Grade: ")        
        dof = input("Date of Birth (YYYY-MM-DD): ")
        subject = input("Subjects (Comma-separated): ")

        print("\nStudent added successfully!")




        
    elif choice == 2:
        print("--- Display All Students ---")
        pass
    elif choice == 3:
        while True:
            print(options)
            press = int(input("Enter your choice: "))

            if press == 1:
                new_name = input("Update students name: ")
            elif press == 2:
                new_grade = input("Update grade: ")
            elif press == 3:
                new_subject = input("Update subject: ")
            elif press == 4:
                print("Going to main menu")
                break
            else:
                print("Please enter valid input!")


    elif choice == 4:
        pass
    elif choice == 5:
        pass
    elif choice == 6:
        print("Thank you for using the Student Data Organizer")
        print("Exiting the program")
        break
    else:
        print("Please enter valid input as shown.")
    
