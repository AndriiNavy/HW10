class Employee:
    """Class to represent an employee with name and salary"""
    count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.count += 1

    def show_employee_info(self):
        print(f"Name: {self.name}, Salary: {self.salary}")

    @classmethod
    def show_total_employees(cls):
        print(f"Total Employees: {cls.count}")

# Створення об'єктів
emp1 = Employee("John", 5000)
emp2 = Employee("Jane", 6000)

emp1.show_employee_info()
emp2.show_employee_info()
Employee.show_total_employees()

# Інформація про клас
print("\nClass Info:")
print("Base class:", Employee.__base__)
print("Namespace:", Employee.__dict__)
print("Class name:", Employee.__name__)
print("Module name:", Employee.__module__)
print("Documentation string:", Employee.__doc__)
