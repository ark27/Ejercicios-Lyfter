import scs_actions as actions
import scs_data as data
import csv

def show_menu():
    print()
    print("-------------------------------------")
    print("Welcome to the Student Control System")
    print("-------------------------------------")
    print()
    print("1. Add Student/s")
    print("2. View all students")
    print("3. Search Student by name")
    print("4. Top 3 highest scores")
    print("5. Average score of all students")
    print("6. Delete Student by name/section")
    print("7. View students that did not pass")
    print("8. Save (Export to CSV)")
    print("9. Load (Import from CSV)")
    print("10. Exit")

def select_menu():
    while True:
        try:
            menu_option = int(input("Select an option from 1 to 10: "))

            if not 1<= menu_option <=10:
                raise ValueError("The selection must be between 1 and 10")
        
        except ValueError as error:
            print (f"Error: {error}")    
        else:
            return menu_option            


def menu_logic(selected_option,students,file_path):

    if selected_option == 1:
        quantity = actions.ask_quantity()
        actions.add_student_info(quantity, students)

    elif selected_option == 2:
        if len(students) == 0:
            print("There are no registered students.")
        else:
            actions.show_students(students)

    elif selected_option == 3:
        search_name = actions.ask_name()
        results = actions.search_by_name(search_name, students)
        
        if len(results) == 0:
            print("Student not found")
        else:
            actions.show_students(results)

    elif selected_option == 4:
        if len(students) == 0:
            print("There are no registered students.")
        else:
            averages = actions.create_students_average(students)
            best_students = actions.top_3_students(averages)
            actions.show_top_3(best_students)

    elif selected_option == 5:
        try:
            averages = actions.create_students_average(students)
            general_average = actions.get_total_average(averages, "Average")

        except ValueError as error:
            print(f"Error: {error}")

        else:
            print(f"Average score of all students is: {general_average:.2f}")


    elif selected_option == 6:
        student_name = actions.ask_name()
        classroom = actions.ask_classroom()
        actions.delete_by_name_and_classroom(student_name, classroom, students)

    elif selected_option == 7:
        failed_students = actions.students_didnt_pass(students)
        if len(failed_students) == 0:
            print("No students with failing grades were found")

        else:
            print("Students who failed at least one subject: ")
            actions.show_students(failed_students)

    elif selected_option == 8:
        try:
            data.export_students(file_path, students)

        except PermissionError:
            print("Unable to save the file. Check permissions or close the file.")

        except (ValueError, csv.Error) as error:
            print(f"Error exporting students: {error}")

        except OSError as error:
            print(f"Error accessing the file: {error}")

    elif selected_option == 9:
        try:
            imported_students = data.import_students(file_path)

        except FileNotFoundError:
            print("No previously exported file was found.")

        except (ValueError, TypeError, KeyError, csv.Error) as error:
            print(f"Error importing students: {error}")

        except OSError as error:
            print(f"Error accessing the file: {error}")

        else:
            students.clear()
            students.extend(imported_students)

            print(f"{len(students)} students imported successfully.")


def run_menu(students,file_path):
    while True:
        show_menu()
        option = select_menu()
        if option == 10:
            print("Thank you for using the Student Control System.")
            break
        else:    
            menu_logic(option,students,file_path)