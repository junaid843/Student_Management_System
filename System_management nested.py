
#dedcribe empty list for storing data of students

records = []
#a: Add student data in students
def add_data():
    name = input("Enter name: ")
    roll_no = input("Enter Roll num: ")
    course = input("Enter course: ")
    marks = int(input("Enter marks: "))
    records.append([name, roll_no, course, marks])

#b: Desplay data of student
def show_data():
    for record in records:
        if record is not None:
            print("--------------------------")
            print(f"Name: {record[0]}")
            print(f"Roll number: {record[1]}")
            print(f"Course: {record[2]}")   
            print(f"Marks: {record[3]}")
            print("--------------------------")

    else:
        print("Data not Found")

#c: Search stedent data using roll number
def search_student():
    if records:
        roll_num = input("Enter roll number for search: ")
        for index, student in enumerate(records):
            if roll_num == student[1]:
                return student, index
        #if no records found so return none
        return None, None
    else:
        print("Unable to search record. Please Enter record First!")        
        return None, None
   
        
    
#d: update student marks 
def update_data():
    found_student, index = search_student()
    if found_student is not None:
        print("---------------")
        print("Record Found")
        print("---------------")
        print(f"Name: {found_student[0]} ")
        print(f"Roll num: {found_student[1]} ")
        print(f"course: {found_student[2]} ")
        print(f"marks: {found_student[3]} ")
    
        update_marks= int(input("Enter your marks again to update"))
        found_student[3] = update_marks
        print("Marks Updater Successfully!!!")
    else:
        print("No Record Found")
#e: delete student data using roll number
def delete_student():
    student, _ = search_student()
    if student is not None:
        records.remove(student)
        print("Student Removed Successfully")
    else:
        print("Student reord not found")

#f: sorting studentsby marks
def sort_student():
    if records:
        records.sort(key=lambda x:x[3], reverse = True)
        print("Students Sorted Successfully by their marks")
    else:
        print("No data found ")

    
while True:
    print("------------------>")
    print("a. Add Student")
    print("b. Desplay Student")
    print("c. Search Student")
    print("d. Update Student")
    print("e. Delete Student")
    print("f. Sort Student")
    print("g. Exit Student")
    print("------------------>")
    user_choice = input("Enter your choice: ")
    

    if user_choice == "a":
        add_data()

    elif user_choice == "b":
        show_data()


    elif user_choice == "c":
        student,_= search_student()
        if student is not None:
            print("----------------------")
            print("---Student found---")
            print("---------------------")
            print(f"Name: {student[0]}")
            print(f"Roll no: {student[1]}")
            print(f"Course: {student[2]}")
            print(f"Marks: {student[3]}")
        else:
            print("Data Not Found")

    elif user_choice == "d":
        update_data()
       
            
    elif user_choice == "e":
        delete_student()
        


    elif user_choice == "f":
        sort_student()


    elif user_choice == "g":
        break


    else:
        print("Invalid choice")

    



    

