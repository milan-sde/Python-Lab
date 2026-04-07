# 1. Write a program to copy one file to another file

source = "source.txt"
destination = "destination.txt"

with open(source, "r") as f1:
    data = f1.read()

with open(destination, "w") as f2:
    f2.write(data)

print("File copied successfully.")