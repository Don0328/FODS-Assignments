'''
Program: Read and display contents of records.csv
'''

import csv

try:
    # Open file in read mode
    with open("records.csv", "r") as file:
        reader = csv.reader(file)

        print("Contents of records.csv:\n")

        # Loop through each row
        for row in reader:
            print(row)

except FileNotFoundError:
    print("Error: records.csv file not found!")