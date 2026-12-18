import csv
subjects = (
    "Python",
    "Mathematics",
    "English",
    "Physics",
    "Data Analytics"
)
students = {}
print("Student Grade Calculator Initialized Successfully!")
def calculate_total(marks):
    return sum(marks)
def calculate_average(marks):
    return sum(marks) / len(marks)
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"
def calculate_result(marks):
    for mark in marks:
        if mark < 40:
            return "FAIL"
    return "PASS"
def get_valid_number(message, minimum, maximum):
    while True:
        try:
            value = float(input(message))
            if minimum <= value <= maximum:
                return value
            else:
                print("Enter a value between", minimum, "and", maximum)
        except ValueError:
            print("Invalid input! Please enter a number.")
def get_roll_number():
    while True:
        roll = input("Enter Roll Number: ").strip()
        if roll == "":
            print("Roll number cannot be empty.")
        else:
            return roll
def add_student():
    print("\n========== ADD STUDENT ==========")
    roll = get_roll_number()
    if roll in students:
        print("Duplicate Roll Number! Student already exists.")
        return
    while True:
        name = input("Enter Student Name: ").strip()
        if name == "" or name.isdigit():
            print("Enter a valid student name.")
        else:
            break
    marks = []
    for subject in subjects:
        mark = get_valid_number(
            "Enter marks in " + subject + ": ", 0, 100
        )
        marks.append(mark)
    attendance = get_valid_number(
        "Enter Attendance Percentage: ", 0, 100
    )
    students[roll] = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }
    print("\nStudent Added Successfully!")   
def display_student_result():
    print("\n========== STUDENT RESULT ==========")
    roll = get_roll_number()
    if roll not in students:
        print("Student not found!")
        return
    student = students[roll]
    marks = student["marks"]
    total = calculate_total(marks)
    average = calculate_average(marks)
    grade = calculate_grade(average)
    result = calculate_result(marks)
    print("\nRoll Number :", roll)
    print("Name        :", student["name"])
    print("\nSubject-wise Marks:")
    for i in range(len(subjects)):
        print(subjects[i], ":", marks[i])
    print("------------------------------------")
    print("Total Marks :", total, "/ 500")
    print("Average     :", round(average, 2))
    print("Highest     :", max(marks))
    print("Lowest      :", min(marks))
    print("Grade       :", grade)
    print("Result      :", result)
    print("Attendance  :", student["attendance"], "%")
    if student["attendance"] >= 75:
        print("Exam Eligibility: ELIGIBLE")
    else:
        print("Exam Eligibility: NOT ELIGIBLE")
    print("====================================")
def class_performance():
    print("\n========== CLASS PERFORMANCE ==========")
    if not students:
        print("No student records available.")
        return
    averages = []
    passed = 0
    failed = 0
    for student in students.values():
        average = calculate_average(student["marks"])
        result = calculate_result(student["marks"])
        averages.append(average)
        if result == "PASS":
            passed += 1
        else:
            failed += 1
    total_students = len(students)
    class_average = sum(averages) / total_students
    pass_percentage = (passed / total_students) * 100
    print("Total Students      :", total_students)
    print("Class Average       :", round(class_average, 2))
    print("Highest Average     :", round(max(averages), 2))
    print("Lowest Average      :", round(min(averages), 2))
    print("Passed Students     :", passed)
    print("Failed Students     :", failed)
    print("Pass Percentage     :", round(pass_percentage, 2), "%")
    print("=======================================")
def find_topper():
    print("\n========== CLASS TOPPER ==========")
    if not students:
        print("No student records available.")
        return
    topper_roll = max(
        students,
        key=lambda roll: calculate_average(students[roll]["marks"])
    )
    topper = students[topper_roll]
    average = calculate_average(topper["marks"])
    print("Name    :", topper["name"])
    print("Roll No :", topper_roll)
    print("Average :", round(average, 2))
    print("Grade   :", calculate_grade(average))
    print("==================================")
def delete_student():
    print("\n========== DELETE STUDENT ==========")
    roll = get_roll_number()
    if roll in students:
        del students[roll]
        print("Student record deleted successfully!")
    else:
        print("Student not found!")
def update_student_marks():
    print("\n========== UPDATE STUDENT MARKS ==========")
    roll = get_roll_number()
    if roll not in students:
        print("Student not found!")
        return
    student = students[roll]
    print("Student Name:", student["name"])
    for i in range(len(subjects)):
        print(i + 1, ".", subjects[i], ":", student["marks"][i])
    choice = int(get_valid_number(
        "Select subject number (1-5): ", 1, 5
    ))
    new_mark = get_valid_number("Enter New Marks: ", 0, 100)
    student["marks"][choice - 1] = new_mark
    print("Marks updated successfully!")
    print("New Average:", round(calculate_average(student["marks"]), 2))
    print("New Grade:", calculate_grade(calculate_average(student["marks"])))
    print("New Result:", calculate_result(student["marks"]))
def student_ranking():
    print("\n========== STUDENT RANKING ==========")
    if not students:
        print("No student records available.")
        return
    ranking = []
    for roll, student in students.items():
        average = calculate_average(student["marks"])
        ranking.append({
            "roll": roll,
            "name": student["name"],
            "average": average,
            "grade": calculate_grade(average)
        })
    ranking.sort(key=lambda x: x["average"], reverse=True)
    print(f"{'Rank':<8}{'Roll No':<10}{'Name':<15}{'Average':<12}{'Grade'}")
    print("-" * 60)
    previous_average = None
    rank = 0
    for position, student in enumerate(ranking, start=1):
        if student["average"] != previous_average:
            rank = position
        print(f"{rank:<8}{student['roll']:<10}"
              f"{student['name']:<15}"
              f"{student['average']:<12.2f}"
              f"{student['grade']}")
        previous_average = student["average"]
    print("=" * 60)
def subject_wise_analysis():
    print("\n========== SUBJECT ANALYSIS ==========")
    if not students:
        print("No student records available.")
        return
    for i in range(len(subjects)):
        subject_marks = []
        for roll, student in students.items():
            subject_marks.append((student["name"], student["marks"][i]))
        values = [item[1] for item in subject_marks]
        highest = max(values)
        lowest = min(values)
        average = sum(values) / len(values)
        topper_names = [
            name for name, mark in subject_marks
            if mark == highest
        ]
        passed = 0
        failed = 0
        for mark in values:
            if mark >= 40:
                passed += 1
            else:
                failed += 1
        print("\nSubject:", subjects[i])
        print("Class Average  :", round(average, 2))
        print("Highest Marks  :", highest)
        print("Lowest Marks   :", lowest)
        print("Topper         :", ", ".join(topper_names))
        print("Students Passed:", passed)
        print("Students Failed:", failed)
        print("-" * 40)
    print("======================================")
def scholarship_eligibility():
    print("\n======= SCHOLARSHIP ELIGIBILITY =======")
    eligible_count = 0
    for roll, student in students.items():
        marks = student["marks"]
        average = calculate_average(marks)
        if (average >= 85 and
            marks[0] >= 80 and
            marks[1] >= 80 and
            calculate_result(marks) == "PASS"):
            eligible_count += 1
            print("\nRoll No :", roll)
            print("Name    :", student["name"])
            print("Average :", round(average, 2))
            print("Status  : Eligible")
    if eligible_count == 0:
        print("No students are eligible for the scholarship.")
    print("\nTotal Eligible Students:", eligible_count)
    print("=======================================")
def reexamination_management():
    print("\n======= RE-EXAMINATION MANAGEMENT =======")
    failed_students = []
    for roll, student in students.items():
        failed_subjects = []
        for i in range(len(subjects)):
            if student["marks"][i] < 40:
                failed_subjects.append(i)
        if failed_subjects:
            failed_students.append(roll)
            print("\nRoll No:", roll)
            print("Name:", student["name"])
            for i in failed_subjects:
                print("Failed Subject:", subjects[i])
                print("Previous Marks:", student["marks"][i])
    if not failed_students:
        print("No students have failed in any subject.")
        return
    roll = get_roll_number()
    if roll not in failed_students:
        print("This student is not in the re-examination list.")
        return
    student = students[roll]
    for i in range(len(subjects)):
        if student["marks"][i] < 40:
            new_mark = get_valid_number(
                "Enter new " + subjects[i] + " marks: ", 0, 100
            )
            student["marks"][i] = new_mark
    average = calculate_average(student["marks"])
    print("\nMarks updated successfully!")
    print("New Total:", calculate_total(student["marks"]))
    print("New Average:", round(average, 2))
    print("New Grade:", calculate_grade(average))
    print("New Result:", calculate_result(student["marks"]))
    print("=========================================")
def compare_students():
    print("\n========== STUDENT COMPARISON ==========")
    roll1 = get_roll_number()
    roll2 = get_roll_number()
    if roll1 not in students or roll2 not in students:
        print("One or both students not found!")
        return
    if roll1 == roll2:
        print("Please enter two different roll numbers.")
        return
    student1 = students[roll1]
    student2 = students[roll2]
    name1 = student1["name"]
    name2 = student2["name"]
    marks1 = student1["marks"]
    marks2 = student2["marks"]
    print("\nStudent 1:", name1)
    print("Student 2:", name2)
    print("\n{:<18}{:<12}{:<12}{}".format(
        "Subject", name1, name2, "Better Performer"
    ))
    for i in range(len(subjects)):
        if marks1[i] > marks2[i]:
            better = name1
        elif marks2[i] > marks1[i]:
            better = name2
        else:
            better = "Tie"
        print("{:<18}{:<12}{:<12}{}".format(
            subjects[i], marks1[i], marks2[i], better
        ))
    average1 = calculate_average(marks1)
    average2 = calculate_average(marks2)
    print("\n", name1, "Average:", round(average1, 2))
    print(name2, "Average:", round(average2, 2))
    if average1 > average2:
        print("Overall Better Performer:", name1)
    elif average2 > average1:
        print("Overall Better Performer:", name2)
    else:
        print("Overall Result: Both students have equal averages.")
    print("========================================")
def attendance_management():
    print("\n========== ATTENDANCE MANAGEMENT ==========")
    if not students:
        print("No student records available.")
        return
    eligible = 0
    not_eligible = 0
    for roll, student in students.items():
        attendance = student["attendance"]
        print("\nRoll No:", roll)
        print("Name:", student["name"])
        print("Attendance:", attendance, "%")
        if attendance >= 75:
            print("Examination Eligibility: ELIGIBLE")
            eligible += 1
        else:
            print("Examination Eligibility: NOT ELIGIBLE")
            not_eligible += 1
    print("\nEligible Students:", eligible)
    print("Not Eligible Students:", not_eligible)
    print("===========================================")
def export_results():
    import os

    print("\n========== EXPORT STUDENT RESULTS ==========")

    if not students:
        print("No records available to export.")
        return
    filename = "student_results.csv"
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Roll Number",
            "Student Name",
            "Python Marks",
            "Mathematics Marks",
            "English Marks",
            "Physics Marks",
            "Data Analytics Marks",
            "Total Marks",
            "Average",
            "Grade",
            "Result",
            "Attendance"
        ])
        for roll, student in students.items():
            marks = student["marks"]
            total = calculate_total(marks)
            average = calculate_average(marks)
            grade = calculate_grade(average)
            result = calculate_result(marks)
            writer.writerow([
                roll,
                student["name"],
                *marks,
                total,
                round(average, 2),
                grade,
                result,
                student["attendance"]
            ])
    print("CSV file created successfully!")
    print("File location:", os.path.abspath(filename))
    os.startfile(os.path.abspath(filename))
def load_sample_data():
    sample_data = {
        "101": ("Rahul", [95,85,80,90,90], 92),
        "102": ("Priya", [90,95,85,88,92], 95),
        "103": ("Ravi", [75,35,80,28,85], 80),
        "104": ("Kiran", [88,88,88,88,88], 88),
        "105": ("Arjun", [65,70,75,60,80], 76),
        "106": ("Sneha", [98,92,95,96,94], 90),
        "107": ("Divya", [45,55,60,35,70], 82),
        "108": ("Naveen", [82,78,85,80,90], 70),
        "109": ("Pooja", [30,45,55,60,65], 96),
        "110": ("Sai", [70,70,70,70,70], 78),
        "111": ("Anil", [85,90,75,80,85], 98),
        "112": ("Lakshmi", [92,88,94,90,96], 85),
        "113": ("Manoj", [40,40,40,40,40], 72),
        "114": ("Swathi", [55,65,75,85,95], 68),
        "115": ("Ramesh", [20,30,35,25,40], 93),
        "116": ("Keerthi", [88,92,88,92,88], 75),
        "117": ("Varun", [78,82,75,80,85], 89),
        "118": ("Meghana", [96,96,96,96,96], 97),
        "119": ("Ajay", [60,50,45,55,65], 65),
        "120": ("Harika", [85,85,85,85,85], 91)
    }
    for roll, data in sample_data.items():
        students[roll] = {
            "name": data[0],
            "marks": data[1],
            "attendance": data[2]
        }
    print("20 Sample Student Records Loaded Successfully!")
load_sample_data()
def display_all_students():
    print("\n========== ALL STUDENTS ==========")
    if not students:
        print("No student records available.")
        return
    
    print(f"{'Roll No':<10}{'Name':<15}{'Average':<10}{'Grade':<8}{'Result':<8}{'Attendance'}")
    print("-" * 70)
    for roll, student in students.items():
        average = calculate_average(student["marks"])
        grade = calculate_grade(average)
        result = calculate_result(student["marks"])
        print(f"{roll:<10}{student['name']:<15}{round(average, 2):<10}{grade:<8}{result:<8}{student['attendance']}%")
    print("==================================")

def main_menu():
    while True:
        print("\n")
        print("=" * 45)
        print("       ADVANCED STUDENT MANAGEMENT")
        print("=" * 45)
        print("1. Add Student")
        print("2. Display Student Result")
        print("3. Display All Students")
        print("4. Class Performance Analysis")
        print("5. Find Class Topper")
        print("6. Delete Student")
        print("7. Update Student Marks")
        print("8. Student Ranking")
        print("9. Subject-Wise Analysis")
        print("10. Scholarship Eligibility")
        print("11. Re-Examination Management")
        print("12. Compare Two Students")
        print("13. Attendance Management")
        print("14. Export Results to CSV")
        print("15. Exit")
        print("=" * 45)
        choice = input("Enter Your Choice: ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            display_student_result()
        elif choice == "3":
            display_all_students()
        elif choice == "4":
            class_performance()
        elif choice == "5":
            find_topper()
        elif choice == "6":
            delete_student()
        elif choice == "7":
            update_student_marks()
        elif choice == "8":
            student_ranking()
        elif choice == "9":
            subject_wise_analysis()
        elif choice == "10":
            scholarship_eligibility()
        elif choice == "11":
            reexamination_management()
        elif choice == "12":
            compare_students()
        elif choice == "13":
            attendance_management()
        elif choice == "14":
            export_results()
        elif choice == "15":
            print("\nThank you for using Student Management System!")
            print("Exiting the application...")
            break
        else:
            print("Invalid choice! Please select between 1 and 15.")

main_menu()