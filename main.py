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
Press 2 to update age 
Press 3 to update Grade
Press 4 to Main menu
'''
students =[]
all_subjects = set()

while True:
    print(menu)

    choice = int(input("Enter your choice: "))


    if choice == 1:
        print("\nEnter student details:")

        id = int(input("Student ID: "))
        name = input("Name: ")
        age = int(input("Age: "))
        grade = input("Grade: ")        
        dob = input("Date of Birth (YYYY-MM-DD): ")
        subject = input("Subjects (Comma-separated): ").split(",")

        

        # students = {'Student ID':id ,'|' 'Name': name,'age': age, 'grade': grade ,'Subjects': subject}
        id_dob = (id,dob)
        
        record = {id:{"name":name,"age":age,"grade":grade,"subjects":subject,"id_dob":id_dob}}

        students.append(record)

        for s in subject:
            all_subjects.add(s.strip())

        print("\nStudent added successfully!")


        
    elif choice == 2:
        print("--- Display All Students ---")
        for record in students:
            for sid,info in record.items():
                print(f"Student ID:{sid} | Name: {info['name']} | Age: {info['age']} | Subjects:{info['subjects']}")

    elif choice == 3:
            
            print(options)
            press = int(input("Enter your choice to update: "))
            sid = int(input("Enter Student ID to update: "))
            
            for record in students:
                
                if sid in record:
                    if press == 1:
                        
                        record[sid]["name"] = input("New name: ")

                    elif press == 2:
                        record[sid]["age"] = int(input("New age: "))

                    elif press == 3:
                        record[sid]["grade"] = input("New grade: ")

                    elif press == 4:
                        print("going back to main menu")
                        break
                    else:
                        print("Enter Valid input")
                    print("Student updated successfully!")

    elif choice == 4:
        sid = int(input("Enter Student ID to delete: "))
        for record in students:
            if sid in record:
                del students[students.index(record)]   # del keyword
                print("Student deleted successfully!")
                break
    elif choice == 5:
         print("\n--- Subjects Offered ---")
         for subject in all_subjects:
            print("-", subject)


    elif choice == 6:
        print("Thank you for using the Student Data Organizer")
        print("Exiting the program")
        break
    else:
        print("Please enter valid input as shown.")
    
