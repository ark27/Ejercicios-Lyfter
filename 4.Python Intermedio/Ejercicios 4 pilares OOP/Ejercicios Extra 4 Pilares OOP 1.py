class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, new_name):
        self._name = new_name

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, new_salary):
        if new_salary < 0:
            raise ValueError("Salary cannot be negative")

        self._salary = new_salary

    def promote(self, percentage):
        if percentage < 0:
            raise ValueError("The raise percentage cannot be negative")

        increase = self.salary * percentage
        self.salary += increase


def main():
    try:
        employee = Employee("Ana", 1000)
        employee.promote(0.1)

    except ValueError as error:
        print(f"Error: {error}")

    else:
        print(f"Name: {employee.name}")
        print(f"Salary: {employee.salary}")


if __name__ == "__main__":
    main()