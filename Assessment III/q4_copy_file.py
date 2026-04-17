'''
Program: Copy content from one file to another with exception handling
'''

try:
    source = input("Enter source file name: ")
    destination = input("Enter destination file name: ")

    # Check if destination already exists
    import os
    if os.path.exists(destination):
        raise FileExistsError("Destination file already exists!")

    with open(source, "r") as src:
        content = src.read()

    with open(destination, "w") as dest:
        dest.write(content)

    print("File copied successfully!")

except FileNotFoundError:
    print("Error: Source file not found!")

except FileExistsError as e:
    print("Error:", e)