'''
Program: Learner class
'''

class Learner:
    def __init__(self, roll_no, name, address, year, program, group):
        self.roll_no = roll_no
        self.name = name
        self.address = address
        self.year = year
        self.program = program
        self.group = group

    def display(self):
        print("\nLearner Details:")
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Address:", self.address)
        print("Year:", self.year)
        print("Program:", self.program)
        print("Group:", self.group)


# Taking input
l = Learner(
    input("Roll No: "),
    input("Name: "),
    input("Address: "),
    input("Year: "),
    input("Program: "),
    input("Group: ")
)

l.display()