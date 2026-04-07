# Create file with numbers
with open("numbers.txt", "w") as f:
    nums = input("Enter numbers separated by space: ")
    f.write(nums)

# Read numbers
with open("numbers.txt", "r") as f:
    numbers = list(map(int, f.read().split()))

# Sort numbers
numbers.sort()

# Write sorted numbers to another file
with open("Sorted.txt", "w") as f:
    for num in numbers:
        f.write(str(num) + " ")

print("Numbers sorted and stored in Sorted.txt")
