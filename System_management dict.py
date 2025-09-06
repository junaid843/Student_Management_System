
student_records = []
#add
def add_data():
    name = input("Enter your Name: ")
    roll_num = input("Enter your Roll num: ")
    course = input("Enter your course: ")
    marks = input("Enter your Marks: ")
    student_records.append({
        "Name": name,
        "Roll number": roll_num,
        "Course": course,
        "Marks": marks
        
    })
    print("Record Added..")
        
    

#Desplay
def desplay_data():
    for records in student_records:
        if records is not None:
            print("---- Record Found ----")
            print("------------------------")
            print("Name:", records["Name"])
            print("Roll number:", records["Roll number"])
            print("Course:", records["Course"])
            print("Marks:", records["Marks"])
            print("------------------------")
        else:
            print("Record not Found")
#Search
def search_data():
    if student_records is not None:
        roll_no =input("Enter roll number to search: ")
        for records in student_records:
            if roll_no == records["Roll number"]:
                print("----Record Found----")
                print("------------------------")
                print("Name:", records["Name"])
                print("Roll number:", records["Roll number"])
                print("Course:", records["Course"])
                print("Marks:", records["Marks"])
                print("------------------------")
            else:
                print("Please Make Sure Your Roll Number is Correct")
    else:
        print("RECORD is Empty")
# Update
def update_data():
    if student_records is not None:
        roll_num = input("Enter your roll number to update records: ")
        for record in student_records:
            if roll_num == record["Roll number"]:
                print("----Record Found----")
                print("------------------------")
                print("Name:", record["Name"])
                print("Roll number:", record["Roll number"])
                print("Course:", record["Course"])
                print("Marks:", record["Marks"])
                print("------------------------")
                update_marks = int(input("Enter marks for update: "))
                record["Marks"] = update_marks
                print("Marks Updated...")
                print("------------------------")
    else:
        print("type '1' to Add Record")
                
#Delete
def delete_data():
    if student_records is not None:
        roll_nm = input("Enter roll number to search student : ")
        for student in student_records:
            if roll_nm == student["Roll number"]:
                student_records.remove(student)
                print("Student Data Deleted..")
            else:
                print("Student not found")
    else:
        print("please Add student first!!!")
#sorting
def sort_data():
    if student_records:
        student_records.sort(key=lambda h:h["Marks"], reverse=True)
        print("Sorting Applied you can check now..")

    else:
        print("Recort is Empty")
         
    

while True:
    print("1. Add Student")
    print("2. Desplay Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Sort Student")
    print("7. Exit Student")

    choice = input("Enter your Choice: ")


    if choice == "1":
        add_data()

    elif choice == "2":
        desplay_data()

    elif choice == "3":
        search_data()
   

    elif choice == "4":
        update_data()

    elif choice == "5":
        delete_data()

    elif choice == "6":
        sort_data()

    elif choice == "7":
        break


    else:
        print("Invalid Choice please Read that Carefully")
