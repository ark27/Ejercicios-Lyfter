import csv
from actions import Student

def export_students(file_path, data):
    headers = ["Name", "Classroom", "Spanish", "English", "Social", "Science"]
    new_data = []
    for student in data:
        new_data.append(student.to_dict())

    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(new_data)
    print("data was saved in CSV")


def import_students(file_path):
    students = []

    with open(file_path, "r", encoding="utf-8", newline="") as file:
        csv_reader = csv.DictReader(file)

        for row in csv_reader:
            student = Student(
                row["Name"],
                row["Classroom"],
                float(row["Spanish"]),
                float(row["English"]),
                float(row["Social"]),
                float(row["Science"])
            )

            students.append(student)

    return students