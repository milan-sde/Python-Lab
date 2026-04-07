try:
    # Taking file names from user
    source = input("Enter source file name: ")
    destination = input("Enter destination file name: ")

    # Opening source file in read mode
    with open(source, "r") as src:
        data = src.read()

    # Opening destination file in write mode
    with open(destination, "w") as dest:
        dest.write(data)

    print("File copied successfully!")

except FileNotFoundError:
    print("Error: Source file not found.")

except PermissionError:
    print("Error: Permission denied while accessing the file.")

except Exception as e:
    print("An unexpected error occurred:", e)