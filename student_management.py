class StudentDatabase:

    __student_list = []

    @classmethod
    def add_student(cls, student_obj):
        """Add a Student object to the student list."""
        cls.__student_list.append(student_obj)

    @classmethod
    def get_all_students(cls):
        """Return all students."""
        return cls.__student_list

    @classmethod
    def find_student_by_id(cls, student_id):
        """Find a student object by ID."""
        for student in cls.__student_list:
            if student.get_student_id() == student_id:
                return student
        return None


class Student:
    def __init__(self, student_id, name, department, is_enrolled=False):
        
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.__is_enrolled = is_enrolled

      
        StudentDatabase.add_student(self)

    
    def get_student_id(self):
        return self.__student_id

    def enroll_student(self):
        
        if self.__is_enrolled:
            raise ValueError(f"Student {self.__student_id} is already enrolled.")
        self.__is_enrolled = True
        print(f"Student {self.__student_id} enrolled successfully.")

    def drop_student(self):
       
        if not self.__is_enrolled:
            raise ValueError(f"Student {self.__student_id} is not enrolled.")
        self.__is_enrolled = False
        print(f"Student {self.__student_id} dropped successfully.")

    def view_student_info(self):
        
        status = "Enrolled" if self.__is_enrolled else "Not Enrolled"
        print(f"ID: {self.__student_id} | Name: {self.__name} | "f"Department: {self.__department} | Status: {status}")



Student("S101", "Alice Johnson", "Computer Science", True)
Student("S102", "Bob Smith", "Electrical Engineering")
Student("S103", "Charlie Brown", "Mechanical Engineering")



while True:
    print("\n===== Student Management Menu =====")
    print("1. View All Students")
    print("2. Enroll Student")
    print("3. Drop Student")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    try:
        if choice == "1":
            students = StudentDatabase.get_all_students()
            if not students:
                print("No students found.")
            else:
                for s in students:
                    s.view_student_info()

        elif choice == "2":
            student_id = input("Enter Student ID to enroll: ")
            student = StudentDatabase.find_student_by_id(student_id)
            if student:
                student.enroll_student()
            else:
                print("Error: Student ID not found.")

        elif choice == "3":
            student_id = input("Enter Student ID to drop: ")
            student = StudentDatabase.find_student_by_id(student_id)
            if student:
                student.drop_student()
            else:
                print("Error: Student ID not found.")

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

    except ValueError as ve:
        print(f"Error: {ve}")
