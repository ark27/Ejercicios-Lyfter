import menu
import csv

def main():
    file_path = "students.csv"
    students = []
    
    menu.run_menu(students,file_path)

if __name__ == "__main__":
    main()