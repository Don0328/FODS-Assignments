'''
Program: Append user data to records.csv
'''

import csv

# Take input from user
name = input("Enter name: ")
roll = input("Enter roll number: ")
program = input("Enter program: ")
year = input("Enter year: ")
group = input("Enter group: ")

# Append to file
with open("records.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([name, roll, program, year, group])

print("Data added successfully!")