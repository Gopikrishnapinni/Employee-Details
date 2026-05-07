class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | "
              f"Department: {self.department} | Salary: {self.salary}")


def main():
    # ===== Default Employees =====
    employees = [
        Employee(201, "Ravi", "IT", 50000),
        Employee(202, "Priya", "HR", 45000),
        Employee(203, "Arjun", "Finance", 60000),
        Employee(204, "Sneha", "Marketing", 40000),
        Employee(205, "Kiran", "Sales", 55000),
    ]

    while True:
        print("\n--- Employee Details Menu ---")
        print("1. Add Employee")
        print("2. Display All Employees")
        print("3. Search by ID")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            emp_id = int(input("Enter ID: "))
            name = input("Enter Name: ")
            department = input("Enter Department: ")
            salary = float(input("Enter Salary: "))
            employees.append(Employee(emp_id, name, department, salary))
            print("Employee Added Successfully!")

        elif choice == "2":
            if not employees:
                print("No employees found!")
            else:
                print("\n--- All Employees ---")
                for e in employees:
                    e.display()

        elif choice == "3":
            sid = int(input("Enter ID to search: "))
            found = False
            for e in employees:
                if e.emp_id == sid:
                    e.display()
                    found = True
                    break
            if not found:
                print("Employee not found!")

        elif choice == "4":
            did = int(input("Enter ID to delete: "))
            for e in employees:
                if e.emp_id == did:
                    employees.remove(e)
                    print("Employee Deleted Successfully!")
                    break
            else:
                print("Employee not found!")

        elif choice == "5":
            print("Exiting... Bye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()