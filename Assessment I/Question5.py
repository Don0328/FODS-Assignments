# A program to calculate total, average, percentage and grade of 6 subjects.

total = 0  # initializes total marks as 0

for i in range(1, 7):  # loop runs 6 times for 6 subjects
    marks = float(input (f"Enter marks of subject {i}: "))  # takes marks input
    total += marks  # adds each subject mark to total

average = total / 6  # calculates average
percentage = average  # assumes each subject is out of 100

# checks grade according to percentage
if percentage >= 85:
    grade = "Distinction"
elif percentage >= 70:
    grade = "First Division"
elif percentage >= 55:
    grade = "Second Division"
elif percentage >= 45:
    grade = "Third Division"
else:
    grade = "Fail"

print(f"Total Marks = {total} out of 600.")  # prints total
print(f"Average = {average}")  # prints average
print(f"Percentage = {percentage}%")  # prints percentage
print(f"Grade = {grade}")  # prints grade