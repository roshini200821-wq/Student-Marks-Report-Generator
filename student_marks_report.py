
import csv

subjects = ["English", "Tamil", "Maths", "Science", "Social"]
students = []

print("STUDENT MARKS REPORT GENERATOR")

with open("student_input.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["Name"]
        marks = []
        issues = []

        for subject in subjects:
            value = row.get(subject, "").strip()

            try:
                mark = int(value)
                if mark < 0 or mark > 100:
                    raise ValueError
            except ValueError:
                issues.append(subject + ": Invalid or missing")
                mark = 0

            marks.append(mark)

        total = sum(marks)
        percentage = total / 5

        if percentage >= 90:
            grade = "A"
        elif percentage >= 80:
            grade = "B"
        elif percentage >= 70:
            grade = "C"
        elif percentage >= 60:
            grade = "D"
        else:
            grade = "F"

        students.append({
            "Name": name,
            "Total": total,
            "Percentage": percentage,
            "Grade": grade,
            "Issues": ", ".join(issues)
        })

students.sort(key=lambda x: x["Total"], reverse=True)

for rank, student in enumerate(students, start=1):
    student["Rank"] = rank

print("\nSTUDENT REPORT")
for student in students:
    print(student)

if students:
    print("\nCLASS TOPPER:", students[0]["Name"])

print("\nSUBJECT-WISE AVERAGE")
for subject in subjects:
    valid_marks = []
    with open("student_input.csv", "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                mark = int(row[subject].strip())
                if 0 <= mark <= 100:
                    valid_marks.append(mark)
            except (ValueError, AttributeError):
                pass

    average = sum(valid_marks) / len(valid_marks) if valid_marks else 0
    print(subject, ":", round(average, 2))

with open("student_report.csv", "w", newline="", encoding="utf-8") as file:
    fields = ["Name", "Total", "Percentage", "Grade", "Rank", "Issues"]
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(students)

with open("student_report.txt", "w", encoding="utf-8") as file:
    file.write("STUDENT MARKS REPORT\n\n")
    for student in students:
        file.write(str(student) + "\n")

print("\nReports generated successfully!")
