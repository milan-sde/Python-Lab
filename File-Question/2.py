'''
Write a program which will compare two files. If they are equal,program should print "Files are equal" else should print Files are different.
'''

file1 = "file1.txt"
file2 = "file2.txt"

with open(file1, "r") as f1, open(file2, "r") as f2:
    content1 = f1.read()
    content2 = f2.read()

if content1 == content2:
    print("Files are equal")
else:
    print("Files are different")