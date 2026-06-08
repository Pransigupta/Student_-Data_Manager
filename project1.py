class Student:
    def __init__(self, roll_no, name, age):
        self.roll_no = roll_no
        self.name = name
        self.age = age

    def display(self):
        print(f"Roll No: {self.roll_no}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print("-" * 20)


class Studentdata:
    def __init__(self):
        self.students = []

    def add_student(self):
        roll_no = int(input("Enter Roll Number: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))

        student = Student(roll_no, name, age)
        self.students.append(student) # for later on adding students we are using Append

        print("Student Added Successfully!")

    def display_students(self):
        if not self.students:
            print("No Records Found!")
            return

        for student in self.students:
            student.display()

    def search_student(self):
        rollno = int(input("Enter rollnumber to Search: "))

        for student in self.students:
            if student.roll_no == rollno:
                print("\nStudent Found:")
                student.display()
                return

        print("Student Not Found!")

    def update_student(self):
        rollno = int(input("Enter rollnumber to Update: "))

        for student in self.students:
            if student.roll_no == rollno:
                student.name = input("Enter New Name: ")
                student.age = int(input("Enter New Age: "))

                print("Record Updated Successfully!")
                return

        print("Student Not Found!")

    def delete_student(self):
        roll_no = int(input("Enter Roll Number to Delete: "))

        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)

                print("Record Deleted Successfully!")
                return

        print("Student Not Found!")


Data = Studentdata()

while True:
    print("\n===== Student Data Manager =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        Data.add_student()

    elif choice == "2":
       Data.display_students()

    elif choice == "3":
        Data.search_student()

    elif choice == "4":
        Data.update_student()

    elif choice == "5":
        Data.delete_student()

    elif choice == "6":
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice!")