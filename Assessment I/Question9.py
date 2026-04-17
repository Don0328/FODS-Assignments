# A menu-driven program to calculate separate sums of positive and negative numbers.

positive_sum = 0  # stores the running total of all positive numbers
negative_sum = 0  # stores the running total of all negative numbers

while True:  # keeps the menu running forever until user picks Exit

    # display the menu options every loop
    print("\n===== MENU =====")
    print("1. Enter a number")
    print("2. Show current sums")
    print("3. Exit")

    choice = input("Enter your choice: ")  # ask user to pick an option

    if choice == "1":  # user wants to enter a number
        num = float(input("Enter a number: "))  # accept decimals too

        if num > 0:  # number is positive (greater than zero)
            positive_sum += num  # add it to the positive total
            print(f"Added {num} to positive sum.")

        elif num < 0:  # number is negative (less than zero)
            negative_sum += num  # add it to the negative total
            print(f"Added {num} to negative sum.")

        else:  # number is exactly zero — doesn't belong in either
            print("Zero is neither positive nor negative. Not counted.")

    elif choice == "2":  # user wants to see the current sums so far
        print(f"Current positive sum: {positive_sum}")
        print(f"Current negative sum: {negative_sum}")

    elif choice == "3":  # user wants to exit the program
        break  # break jumps OUT of the while loop completely

    else:  # user typed something that isn't 1, 2, or 3
        print("Invalid choice! Please enter 1, 2, or 3.")

# this part runs AFTER the loop ends (after user picks Exit)
print("\n===== FINAL RESULTS =====")
print("Sum of positive numbers:", positive_sum)
print("Sum of negative numbers:", negative_sum)