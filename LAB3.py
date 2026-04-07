num_students = int(input("Enter the number of students: "))

students = []  

print("\n" + "=" * 70)
print("Marks Report Generation System".center(70))
print("=" * 70)

for i in range(num_students):
    print(f"\nEntering details for Student {i + 1}")

    name = input("Enter student name: ")
    marks1 = int(input("Enter marks for subject 1 (0-100): "))
    if(marks1 < 0 or marks1 > 100):
        print(f"Invalid marks {marks1}")
        break

    marks2 = int(input("Enter marks for subject 2 (0-100): "))
    if(marks2 < 0 or marks2 > 100):
        print(f"Invalid marks {marks2}")
        break

    marks3 = int(input("Enter marks for subject 3 (0-100): "))
    if(marks3 < 0 or marks3 > 100):
        print(f"Invalid marks {marks3}")
        break

    total = marks1 + marks2 + marks3
    percentage = (total / 300) * 100

    if percentage >= 90:
        grade = 'A'
    elif percentage >= 80:
        grade = 'B'
    elif percentage >= 70:
        grade = 'C'
    elif percentage >= 60:
        grade = 'D'
    else:
        grade = 'F'

    students.append([name, marks1, marks2, marks3, total, percentage, grade])



print("\n" + "=" * 100)
print("FINAL STUDENT RESULT TABLE".center(100))
print("=" * 100)

print(f"{'Name':<15}{'Sub1':<8}{'Sub2':<8}{'Sub3':<8}"
      f"{'Total':<10}{'Percentage':<15}{'Grade':<8}")
print("-" * 100)

for s in students:
    print(f"{s[0]:<15}{s[1]:<8}{s[2]:<8}{s[3]:<8}"
          f"{s[4]:<10}{s[5]:<14.2f}{s[6]:<8}")

print("=" * 100)
print("End of Reports".center(100))
print("=" * 100)
