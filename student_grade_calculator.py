name = input("Student name: ")

grades = []

for i in range(5):
    grade = float(input(f"Enter grade {i + 1}: "))
    grades.append(grade)

average = sum(grades) / len(grades)

print("\nStudent:", name)
print("Grades:", grades)
print("Average:", round(average, 2))

if average >= 90:
    print("Excellent!")
elif average >= 70:
    print("Good!")
elif average >= 50:
    print("Passed!")
else:
    print("Failed!")
