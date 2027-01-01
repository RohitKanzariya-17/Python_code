
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Employee Name:", self.name)
        print("Age:", self.age)


# Inheritance
class Employee(Person):
    def __init__(self, name, age, department, basic_salary):
        super().__init__(name, age)
        self.department = department
        self.basic_salary = basic_salary

    def display_employee(self):
        print("\n--- Employee Details ---")
        self.display_person()
        print("Department:", self.department)
        print("Basic Salary:", self.basic_salary)

    # Nested function
    def calculate_salary(self, bonus):

        def total_salary():
            return self.basic_salary + bonus

        return total_salary()


# Create Employee Object
emp1 = Employee("Rohit", 21, "IT", 25000)

# Display Employee Details
emp1.display_employee()

# Calculate Salary
bonus = 5000
total = emp1.calculate_salary(bonus)

print("Bonus:", bonus)
print("Total Salary:", total)


# Reflection Functions
print("\n--- Reflection Functions ---")

# hasattr()
print("Employee Exists:", hasattr(emp1, "name"))

# getattr()
print("Employee Name:", getattr(emp1, "name"))

# setattr()
setattr(emp1, "city", "Rajkot")
print("Employee City:", getattr(emp1, "city"))

# isinstance()
print("Is Employee Object:", isinstance(emp1, Employee))

# issubclass()
print("Is Employee Child of Person:", issubclass(Employee, Person))

# vars()
print("Employee Attributes:", vars(emp1))

# callable()
print("Is display_employee Callable:", callable(emp1.display_employee))
