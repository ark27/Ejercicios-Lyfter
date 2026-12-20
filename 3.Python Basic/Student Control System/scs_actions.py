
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


def validate_duplicate_student(student_name,classroom, students): #se puede alimentar en menu cuando se haya completado el ask_name y ask_classroom
    for student in students:
        if student.get("Name").lower() == student_name.lower() and student.get("Classroom") == classroom:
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

        student = {
            "Name":name,
            "Classroom":classroom,
            "Spanish":spanish,
            "English":english,
            "Social": social,
            "Science":science
            }
        print ("new added student: ")
        print (student)
        students.append(student)

    return students

def show_students(students):
    for student in students:
        for key, value in student.items():
            print (f"{key} : {value}")
        print()


def create_students_average (students):
    list_average = []
    for student in students:
        average_per_student = (student.get("Spanish") + student.get("English") + student.get("Science") + student.get("Social"))/4
        name_average = student.get("Name")
        classroom_average = student.get("Classroom") 
        student_average = {
                            "Name":name_average,
                            "Classroom":classroom_average,
                            "Average":average_per_student
        }
        list_average.append(student_average)
    return list_average

def get_average_for_sort(student_record_w_average):
    return student_record_w_average["Average"]


def top_3_students(list_average):
    best_students = sorted(list_average, key=get_average_for_sort, reverse=True)

    return best_students[:3]


def show_top_3(best_students):
    print("----- TOP 3 STUDENTS -----")

    for position, student in enumerate(best_students, start=1):
        print(f"Position: {position}")
        print(f"Name: {student['Name']}")
        print(f"Classroom: {student['Classroom']}")
        print(f"Average: {student['Average']:.2f}")
        print()

def get_total_average(list_average, key_average):
    total = 0

    if len(list_average) == 0:
        raise ValueError("There are no registered students")

    for dic_average in list_average:
        total += dic_average.get(key_average)

    total_average = total / len(list_average)

    return total_average


def search_by_name (student_name, students): #esta se puede alimentar de ask_name
    matching_students = []
    for student in students:
        if student.get("Name").lower() == student_name.lower():
            matching_students.append(student)

    return matching_students


def delete_by_name_and_classroom(student_name,classroom, students):
    for index, student in enumerate(students):
        if student.get("Name").lower() == student_name.lower() and student.get("Classroom") == classroom:
            confirmation = input(f"Student found, Are you sure you want to delete {student_name}? (Y/N:) ").strip().upper()

            if confirmation == "Y":
                deleted_student = students.pop(index)
                print (f"{deleted_student.get("Name")} was deleted from students records")
            else:
                print("deletion cancelled")

            break
    else:
        print ("No student was found")


def students_didnt_pass(students):
    didnt_pass =[]
    for student in students:
        not_passed = False
        not_passed_student = {
                        "Name" : student.get("Name"),
                        "Classroom" : student.get("Classroom")
                    }
        for subject, grade in student.items():
            if subject not in ["Name", "Classroom"] and grade < 60:
                not_passed_student[subject] = grade
                not_passed = True
        if not_passed:
            didnt_pass.append(not_passed_student)
    
    return didnt_pass