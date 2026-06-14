import csv

file_name = "students.csv"

students=[]
roll_nos = set()

#------------------LOAD STUDENTS---------------------
def load_students():
    
    students.clear()
    roll_nos.clear()

    try:
        with open(file_name,'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                student = {
                    "roll": int(row["roll"]),
                    "name": row["name"],
                    "marks": int(row["marks"])
                }
                students.append(student)
                roll_nos.add(student["roll"])     
    except FileNotFoundError:
        with open(file_name,'w',newline="") as f:
            writer = csv.DictWriter(f,fieldnames=["roll","name","marks"])
            writer.writeheader()

#------------------ADD STUDENT---------------------------
def add_student():
    try:
        roll = int(input("\nEnter the Roll number:"))
    except ValueError:
        print("\nNumeric Value Expected\n")
        return

    if roll in roll_nos:
        print("\n-------------------------------------------------------------")
        print("Roll No already exists")
        print("-------------------------------------------------------------\n")
        return

    name = input("Enter the Name: ")

    try:
        marks = int(input("Enter the marks (0-100): "))
    except ValueError:
        print("\nNumeric Value Expected\n")
        return
        
    if marks < 0 or marks > 100:
        print("Invalid marks.")
        return
    
    student = {"roll": roll,"name": name,"marks": marks}
    with open(file_name,'a',newline="") as f:
        writer = csv.DictWriter(f,fieldnames=["roll","name","marks"])
        writer.writerow(student)
    students.append(student)
    roll_nos.add(roll)
    print("\n-------------------------------------------------------------")
    print(f"Student Added:\nRoll No = {roll}\nName = {name}\nMarks = {marks}")
    print("-------------------------------------------------------------\n")


#--------------------------VIEW STUDENTS---------------------------
def view_students():
    print("\n-------------------------------------------------------------")
    print("|Roll No |Name |Marks |")
    for s in students:
        print(f"|{s['roll']} |{s['name']} |{s['marks']} |")
    print("-------------------------------------------------------------\n")

#---------------------------SEARCH STUDENT----------------------------
def search_student():
    try:
        roll_find = int(input("Enter Roll Number of the student:"))
    except ValueError:
        print("Numeric value Expected")
        return

    print("\n-------------------------------------------------------------")
    print("|Roll No |Name |Marks |")
    found = False
    for s in students:
        if s["roll"] ==  roll_find:
            print(f"|{s['roll']} |{s['name']} |{s['marks']} |")
            found = True
            break
    if not found:
        print("Student not found")
    print("-------------------------------------------------------------\n")

#----------------------FIND TOPPER--------------------------------
def find_topper():
    if not students:
        print("\nNo data Found\n")
        return
    
    topper = students[0]
    print("\n-------------------------------------------------------------")
    for s in students:
        if s["marks"] > topper["marks"]:            
            topper = s
    print(f"\nTopper: {topper['roll']} | {topper['name']} | {topper['marks']}")
    print("-------------------------------------------------------------\n")

#-------------------------CALCULATE AVERAGE------------------------------
def calc_average():
    if not students:
        print("\nNo data Found\n")
        return
    total = sum(s["marks"] for s in students)
    avg = total/len(students)
    print("\n-------------------------------------------------------------")
    print(f"\nAverage = {avg:.2f}\n")
    print("-------------------------------------------------------------\n")

#---------------------------MAIN MENU--------------------------------------
def main():
    load_students()

    while True:
        try:
            choice = int(input("1.Add a new student\n2.View all Students\n3.Search Student(by Roll Number)\n4.Find topper\n5.Calculate Average\n6.Exit program\nEnter the option: "))
        except ValueError:
            print("\nNumeric Value expected.\n")
            continue

        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            find_topper()
        elif choice == 5:
            calc_average()
        elif choice == 6:
            break
        else:
            print("Invalid Option.")

main()