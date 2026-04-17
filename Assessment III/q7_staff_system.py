'''
Program: Staff Management System using CSV
Stores and displays staff details with exception handling
'''

import csv

class Staff:
    def __init__(self, emp_id, name, address, phone, marital_status, dependents, salary):
        self.emp_id = emp_id
        self.name = name
        self.address = address
        self.phone = phone
        self.marital_status = marital_status
        self.dependents = dependents
        self.salary = salary


# Function to add staff to CSV
def add_staff():
    try:
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        address = input("Enter Address: ")
        phone = input("Enter Phone: ")
        marital_status = input("Enter Marital Status: ")
        dependents = input("Enter Dependents: ")
        salary = input("Enter Salary: ")

        staff = Staff(emp_id, name, address, phone, marital_status, dependents, salary)

        with open("staff.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                staff.emp_id,
                staff.name,
                staff.address,
                staff.phone,
                staff.marital_status,
                staff.dependents,
                staff.salary
            ])

        print("Staff added successfully!\n")

    except Exception as e:
        print("Error:", e)


# Function to view staff
def view_staff():
    try:
        with open("staff.csv", "r") as file:
            reader = csv.reader(file)
            print("\n--- Staff Records ---")
            for row in reader:
                print(row)

    except FileNotFoundError:
        print("No staff records found!")


# Menu system
while True:
    print("\n1. Add Staff")
    print("2. View Staff")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_staff()
    elif choice == "2":
        view_staff()
    elif choice == "3":
        print("Exiting program...")
        break
    else:
        print("Invalid choice!")