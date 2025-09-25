# Student names and marks
students = ["Alice", "Bob", "Charlie", "David", "Eve"]
marks = [85, 92, 78, 88, 95]

# Calculate average
average = sum(marks) / len(marks)

# Print summary with grades
print("📊 Student Marks Summary")
for i in range(len(students)):
    mark = marks[i]
    if mark >= 90:
        grade = "A"
    elif mark >= 80:
        grade = "B"
    elif mark >= 70:
        grade = "C"
    elif mark >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"{students[i]}: {mark} – Grade {grade}")

print(f"Average marks: {average:.1f}")
