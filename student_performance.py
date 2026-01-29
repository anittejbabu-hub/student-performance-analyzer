def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "Fail"

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("\nEnter student name: ")
    marks = []

    for j in range(3):
        mark = int(input(f"Enter mark {j+1}: "))
        marks.append(mark)

    total = sum(marks)
    avg = total / 3
    grade = calculate_grade(avg)

    students.append((name, total, avg, grade))

with open("students_data.txt", "w") as file:
    for s in students:
        file.write(f"{s[0]}, Total: {s[1]}, Avg: {s[2]:.2f}, Grade: {s[3]}\n")

print("\nStudent Performance Saved Successfully!")
