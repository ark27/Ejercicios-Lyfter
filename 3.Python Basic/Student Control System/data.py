import csv

def export_students(file_path, data):
    headers = ["Name", "Classroom", "Spanish", "English", "Social", "Science"]

    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(data)
    print("data was saved in CSV")


def import_students(file_path):
    students = []

    with open(file_path, "r", encoding="utf-8", newline="") as file:
        csv_reader = csv.DictReader(file)

        for student in csv_reader:
            student["Spanish"] = float(student["Spanish"])
            student["English"] = float(student["English"])
            student["Social"] = float(student["Social"])
            student["Science"] = float(student["Science"])

            students.append(student)

    return students