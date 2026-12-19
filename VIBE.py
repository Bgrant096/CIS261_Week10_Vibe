#Brandon Grant
#CIS261
#VIBE Coding

import csv


def calculate_average(scores):
    """Return the arithmetic mean of a student's test scores."""
    return sum(scores) / len(scores)


def calculate_grade(average):
    """Return the letter grade for a percentage average."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


class Student:
    def __init__(self, name, student_id, test_scores):
        self.name = name
        self.student_id = student_id
        self.test_scores = test_scores
        self.update_average_and_grade()

    def update_test_score(self, test_number, score):
        self.test_scores[test_number - 1] = score
        self.update_average_and_grade()

    def update_average_and_grade(self):
        self.average = calculate_average(self.test_scores)
        self.grade = calculate_grade(self.average)


def get_score(test_number):
    """Prompt until the user enters a test score from 0 through 100."""
    while True:
        try:
            score = float(input(f"Enter Test {test_number} score (0-100): "))
        except ValueError:
            print("Please enter a numeric score.")
            continue

        if 0 <= score <= 100:
            return score
        print("Score must be between 0 and 100.")


def add_student(records):
    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be blank.")
        return
    if student_id in records:
        print(f"Student ID {student_id} is already in the records.")
        return

    first_name = input("Enter student first name: ").strip()
    if not first_name:
        print("Student first name cannot be blank.")
        return

    last_name = input("Enter student last name: ").strip()
    if not last_name:
        print("Student last name cannot be blank.")
        return

    name = f"{first_name} {last_name}"
    scores = [get_score(test_number) for test_number in range(1, 4)]
    student = Student(name, student_id, scores)
    records[student_id] = student
    print(f"Student added successfully: {name} (ID: {student_id}).")
    print(f"Average: {student.average:.2f}")
    print(f"Grade: {student.grade}")


def update_test_score(records):
    student_id = input("Enter student ID: ").strip()
    if student_id not in records:
        print(f"No student with ID {student_id} was found. Add the student first.")
        return

    while True:
        test_choice = input("Which test score should be updated (1, 2, or 3)? ").strip()
        if test_choice in {"1", "2", "3"}:
            test_number = int(test_choice)
            break
        print("Choose Test 1, Test 2, or Test 3.")

    score = get_score(test_number)
    student = records[student_id]
    student.update_test_score(test_number, score)
    print(f"Test {test_number} updated successfully for {student.name}.")
    print(f"Average: {student.average:.2f}")
    print(f"Grade: {student.grade}")


def display_student(student):
    print(f"\nStudent: {student.name}")
    print(f"Student ID: {student.student_id}")
    for test_number, score in enumerate(student.test_scores, start=1):
        print(f"Test {test_number}: {score:g}")
    print(f"Average: {student.average:.2f}")
    print(f"Grade: {student.grade}")


def view_student(records):
    student_id = input("Enter student ID: ").strip()
    if student_id not in records:
        print(f"No student with ID {student_id} was found.")
        return

    display_student(records[student_id])


def search_student_by_name(records):
    name = input("Enter student name to search: ").strip()
    if not name:
        print("Student name cannot be blank.")
        return

    matches = [
        student
        for student in records.values()
        if student.name.casefold() == name.casefold()
    ]
    if not matches:
        print(f"No student named {name} was found.")
        return

    print(f"Found {len(matches)} student record(s) matching '{name}'.")
    for student in sorted(matches, key=lambda match: match.student_id.casefold()):
        display_student(student)


def format_student_table(records):
    headers = ("Student ID", "Name", "Test 1", "Test 2", "Test 3", "Average", "Grade")
    rows = []
    for student_id in sorted(records, key=str.casefold):
        student = records[student_id]
        rows.append((
            student_id,
            student.name,
            *(f"{score:.2f}" for score in student.test_scores),
            f"{student.average:.2f}",
            student.grade,
        ))

    widths = [
        max(len(header), *(len(row[index]) for row in rows))
        for index, header in enumerate(headers)
    ]
    separator = "+-" + "-+-".join("-" * width for width in widths) + "-+"

    lines = [
        separator,
        "| " + " | ".join(
        header.ljust(width) for header, width in zip(headers, widths)
        ) + " |",
        separator,
    ]
    for row in rows:
        cells = [
            value.rjust(width) if index in {2, 3, 4, 5} else value.ljust(width)
            for index, (value, width) in enumerate(zip(row, widths))
        ]
        lines.append("| " + " | ".join(cells) + " |")
    lines.append(separator)
    return "\n".join(lines)


def view_all_students(records):
    if not records:
        print("No student records found.")
        return

    print(format_student_table(records))


def load_student_records():
    try:
        file = open("student_grades.txt", "r", encoding="utf-8", newline="")
    except FileNotFoundError:
        return {}

    records = {}
    with file:
        reader = csv.reader(file, delimiter="|")
        for line_number, row in enumerate(reader, start=1):
            if not row:
                continue
            if len(row) != 7:
                raise ValueError(
                    f"student_grades.txt line {line_number} has an invalid number of fields."
                )

            name, student_id = row[:2]
            if not student_id or not name:
                raise ValueError(
                    f"student_grades.txt line {line_number} is missing a student ID or name."
                )
            if student_id in records:
                raise ValueError(
                    f"student_grades.txt contains duplicate student ID {student_id}."
                )

            try:
                scores = [float(score) for score in row[2:5]]
            except ValueError as error:
                raise ValueError(
                    f"student_grades.txt line {line_number} contains a non-numeric test score."
                ) from error
            if any(not 0 <= score <= 100 for score in scores):
                raise ValueError(
                    f"student_grades.txt line {line_number} has a score outside 0-100."
                )

            records[student_id] = Student(name, student_id, scores)

    return records


def save_student_records(records):
    try:
        with open("student_grades.txt", "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file, delimiter="|")
            for student_id in sorted(records, key=str.casefold):
                student = records[student_id]
                writer.writerow((
                    student.name,
                    student.student_id,
                    *(f"{score:.2f}" for score in student.test_scores),
                    f"{student.average:.2f}",
                    student.grade,
                ))
    except OSError as error:
        print(f"Could not save student records to student_grades.txt: {error}")
        return

    record_word = "record" if len(records) == 1 else "records"
    print(f"Successfully saved {len(records)} student {record_word} to student_grades.txt.")


def view_class_statistics(records):
    if not records:
        print("No student records available for class statistics.")
        return

    students = list(records.values())
    highest = max(students, key=lambda student: student.average)
    lowest = min(students, key=lambda student: student.average)
    class_average = sum(student.average for student in students) / len(students)

    print("\nClass Statistics")
    print(
        f"Highest average: {highest.average:.2f} "
        f"({highest.name}, ID: {highest.student_id})"
    )
    print(
        f"Lowest average: {lowest.average:.2f} "
        f"({lowest.name}, ID: {lowest.student_id})"
    )
    print(f"Class average: {class_average:.2f}")


def main():
    try:
        records = load_student_records()
    except (OSError, ValueError) as error:
        print(f"Could not load student records from student_grades.txt: {error}")
        return

    if records:
        record_word = "record" if len(records) == 1 else "records"
        print(f"Successfully loaded {len(records)} student {record_word} from student_grades.txt.")
    else:
        print(
            "No saved student records found in student_grades.txt. "
            "Starting with an empty record list."
        )

    menu = (
        "\nStudent Records Menu\n"
        "1. Add student\n"
        "2. Update test score\n"
        "3. View student record\n"
        "4. View all student records\n"
        "5. View class statistics\n"
        "6. Search student by name\n"
        "7. Save all student records\n"
        "8. Exit (or press ESC)"
    )

    while True:
        print(menu)
        choice = input("Choose an option (1-8 or ESC): ").strip()

        if choice == "1":
            add_student(records)
        elif choice == "2":
            update_test_score(records)
        elif choice == "3":
            view_student(records)
        elif choice == "4":
            view_all_students(records)
        elif choice == "5":
            view_class_statistics(records)
        elif choice == "6":
            search_student_by_name(records)
        elif choice == "7":
            save_student_records(records)
        elif choice in {"8", "\x1b"}:
            print("Goodbye. Any changes not saved to student_grades.txt will be lost.")
            break
        else:
            print("Invalid option. Choose a number from 1 to 8 or press ESC.")


if __name__ == "__main__":
    main()
