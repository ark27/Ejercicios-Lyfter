import scs_data as data
import scs_menu as menu
import csv

def main():
    file_path = "students.csv"
    students = []

    # Importar estudiantes al iniciar el programa
    try:
        students = data.import_students(file_path)

    except FileNotFoundError:
        print("No previously exported file was found.")
        print("Starting with an empty student list.")

    except (ValueError, TypeError, KeyError, csv.Error) as error:
        print(f"Error importing student data: {error}")
        return

    except OSError as error:
        print(f"Error accessing the file: {error}")
        return

    else:
        if len(students) == 0:
            print("There are no registered students.")
        else:
            print(f"{len(students)} students imported successfully.")

    menu.run_menu(students,file_path)

if __name__ == "__main__":
    main()