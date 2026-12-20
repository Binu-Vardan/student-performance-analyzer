
students = [
    {"name": "Aarav", "maths": 85, "physics": 78, "chemistry": 92},
    {"name": "Diya", "maths": 92, "physics": 88, "chemistry": 95},
    {"name": "Kabir", "maths": 67, "physics": 72, "chemistry": 80},
    {"name": "Ananya", "maths": 95, "physics": 91, "chemistry": 89},
    {"name": "Rohan", "maths": 45, "physics": 58, "chemistry": 65},
    {"name": "Meera", "maths": 78, "physics": 85, "chemistry": 90},
    {"name": "Ishaan", "maths": 35, "physics": 42, "chemistry": 55},
    {"name": "Priya", "maths": 88, "physics": 94, "chemistry": 97}
]


def student_performance_analyzer(students, total):
    print("--STUDENT PERFORMANCE ANALYZER--")
    print("-" * 30)

    students_total = {}
    percentages = []

    for student in students:
        marks = [value for key, value in student.items() if key != "name"]

        total_marks = sum(marks)
        percentage = (total_marks / total) * 100

        print(f"{student['name']}: {total_marks}/{total} | {percentage:.2f}%")

        students_total[student["name"]] = total_marks
        percentages.append(percentage)

    print("-" * 30)
    print("Total students:", len(students))

    topper = max(students_total, key=students_total.get)

    print("Overall topper:", topper)
    print(f"Highest marks: {students_total[topper]}/{total}")

    class_average = sum(percentages) / len(percentages)
    print(f"Class average: {class_average:.2f}%")


student_performance_analyzer(students, 300)
