class Student:
    def __init__(self, name, classroom, spanish_score, english_score, social_score, science_score):
        self.name = name
        self.classroom = classroom
        self.spanish = spanish_score
        self.english = english_score
        self.social = social_score
        self.science = science_score

    def average(self):
        average = (self.spanish + self.english + self.social + self.science)/4
        return average

    def to_dict(self):
        student_dict = {
            "Name": self.name,
            "Classroom": self.classroom,
            "Spanish": self.spanish,
            "English": self.english,
            "Social": self.social,
            "Science": self.science
        }
        
        return student_dict

    def get_failed_scores(self):

        if self.spanish < 60 or self.english < 60 or self.social < 60 or self.science < 60:

            students_failed = {
                "Name": self.name,
                "Classroom": self.classroom,
            }
            
            if self.spanish < 60:
                students_failed["Spanish"] = self.spanish

            if self.english < 60:
                students_failed["English"] = self.english

            if self.social < 60:
                students_failed["Social"] = self.social

            if self.science < 60:
                students_failed["Science"] = self.science
            
            return students_failed

        else:
            return False

def ask_quantity():
    while True:
        try:
            qty_students = int(input("How many students do you want to register? "))
            
            if qty_students <= 0:
                raise ValueError("The quantity must be 1 or greater")

        except ValueError as error:
            print(f"Error: {error}")

        else:
            return qty_students

def ask_name():
    while True:
        try:
            name = input("enter student name & last name: ").strip()

            if not name.replace(" ", "").isalpha():
                raise ValueError("The name can only contain letters and spaces")
                
        except ValueError as error:
            print(f"Error: {error}")
        else:
            return name


def ask_classroom():
    valid_classroom = ["7A", "7B", "7C", "8A", "8B", "9A", "9B", "10A", "10B", "11A", "11B"]

    while True:
        try:
            classroom = input("enter classroom: ").strip().upper()

            if classroom not in valid_classroom:
                raise ValueError("valid classroom are: 7A, 7B, 7C, 8A, 8B, 9A, 9B, 10A, 10B, 11A and 11B")

        except ValueError as error:
            print(f"Error: {error}")

        else:
            return classroom


def ask_grade(subject):
    while True:
        try:
            subject_grade = float(input(f"Enter {subject} grade: "))

            if not 0 <= subject_grade <= 100:
                raise ValueError("The grade must be between 0 and 100")
    
        except ValueError as error:
            print (f"Error: {error}")    
        else:
            return subject_grade


def validate_duplicate_student(student_name,classroom, students):
    for student in students:
        if student.name.lower() == student_name.lower() and student.classroom == classroom:
            raise ValueError ("This student already exists, add a different one")


def add_student_info(quantity,students):

    for number in range(0,quantity):
        print(f"Information for Student {number+1}")

        while True:
            try:
                name = ask_name()
                classroom = ask_classroom()
                
                validate_duplicate_student(name,classroom,students)

            except ValueError as error:
                print(f"Error: {error}")

            else:
                break

        spanish = ask_grade("spanish")
        english = ask_grade("english")
        social = ask_grade("social")
        science = ask_grade("science")

        student = Student(name,classroom,spanish,english,social,science)
        print(f"New student added: {student.name}")
        students.append(student)

    return students


def show_students(students):
    for student in students:
        print(f"Name: {student.name}")
        print(f"Classroom: {student.classroom}")
        print(f"Spanish: {student.spanish}")
        print(f"English: {student.english}")
        print(f"Social: {student.social}")
        print(f"Science: {student.science}")
        print()    


def get_average_for_sort(student):
    return student.average()

def top_3_students(students):
    best_students = sorted(students, key=get_average_for_sort, reverse=True)

    return best_students[:3]


def show_top_3(best_students):
    print("----- TOP 3 STUDENTS -----")

    for position, student in enumerate(best_students, start=1):
        print(f"Position: {position}")
        print(f"Name: {student.name}")
        print(f"Classroom: {student.classroom}")
        print(f"Average: {student.average():.2f}")
        print()

def get_total_average(students):
    total = 0

    if len(students) == 0:
        raise ValueError("There are no registered students")

    for student in students:
        total += student.average()

    total_average = total / len(students)

    return total_average


def search_by_name (student_name, students):
    matching_students = []
    for student in students:
        if student.name.lower() == student_name.lower():
            matching_students.append(student)

    return matching_students


def delete_by_name_and_classroom(student_name,classroom, students):
    for index, student in enumerate(students):
        if student.name.lower() == student_name.lower() and student.classroom == classroom:
            confirmation = input(f"Student found, Are you sure you want to delete {student_name}? (Y/N:) ").strip().upper()

            if confirmation == "Y":
                deleted_student = students.pop(index)
                print (f"{deleted_student.name} was deleted from students records")
            else:
                print("deletion cancelled")

            break
    else:
        print ("No student was found")


def students_didnt_pass(students):

    students_that_failed =[]

    for student in students:    
        if student.get_failed_scores() == False:
            continue

        else:
            students_that_failed.append(student.get_failed_scores())
    
    return students_that_failed

def show_failed_students(list_failed_students):
    for student in list_failed_students:
        for key, value in student.items():
            print (f"{key}: {value}")
        print()
