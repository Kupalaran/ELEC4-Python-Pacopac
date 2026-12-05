# Name:     Pacopac,Ace M.
# Section:  IV-BSIT A
# Activity: P5 - Student Information File System
# Date:     2026-12-05

import os

# students.txt is kept in the same folder as this program,
# so it works no matter where the program is run from.
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.txt")
SEPARATOR = "|"   


# ---------- File functions (all use with open) ----------

def load_records():
    records = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                line = line.strip()
                if not line:                       # skip blank lines
                    continue
                parts = line.split(SEPARATOR)
                if len(parts) != 4:                # skip broken lines
                    continue
                student_id, name, section, average = parts
                try:
                    average = float(average)
                except ValueError:                 # skip a line with a bad average
                    continue
                records.append({"id": student_id, "name": name,
                                "section": section, "average": average})
        print(f"Loaded {len(records)} record(s) from students.txt.")
    except FileNotFoundError:
        print("students.txt not found yet. Starting with an empty list.")
    return records


def save_records(records):
    # "w" rewrites the whole file, so updates are saved correctly
    with open(FILE_NAME, "w") as file:
        for student in records:
            file.write(f"{student['id']}{SEPARATOR}{student['name']}{SEPARATOR}"
                       f"{student['section']}{SEPARATOR}{student['average']:.2f}\n")


# ---------- Input helpers ----------

def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text == "":
            print("This field cannot be blank.")
        elif SEPARATOR in text:
            print(f"Please don't use the '{SEPARATOR}' character.")
        else:
            return text


def read_average(prompt):
    while True:
        try:
            average = float(input(prompt))
            if 0 <= average <= 100:
                return average
            print("Average must be from 0 to 100.")
        except ValueError:                         # letters instead of a number
            print("Invalid average. Please enter a number.")


def find_student(records, student_id):
    for student in records:
        if student["id"].lower() == student_id.lower():
            return student
    return None


def show_student(student):
    print(f"ID: {student['id']} | Name: {student['name']} | "
          f"Section: {student['section']} | Average: {student['average']:.2f}")


# ---------- Menu actions ----------

def add_student(records):
    student_id = read_text("Student ID: ")
    if find_student(records, student_id):
        print(f"A student with ID {student_id} already exists.")
        return
    name = read_text("Full name: ")
    section = read_text("Course/Section: ")
    average = read_average("General average: ")
    records.append({"id": student_id, "name": name,
                    "section": section, "average": average})
    save_records(records)
    print("Student added and saved.")


def display_all(records):
    if not records:
        print("No records yet.")
        return
    print(f"\n--- All Students ({len(records)}) ---")
    for student in records:
        show_student(student)


def search_by_id(records):
    student_id = input("Enter student ID to search: ").strip()
    student = find_student(records, student_id)
    if student:
        show_student(student)
    else:
        print(f"No student found with ID {student_id}.")


def update_student(records):
    student_id = input("Enter student ID to update: ").strip()
    student = find_student(records, student_id)
    if not student:
        print(f"No student found with ID {student_id}.")
        return
    print("Current record:")
    show_student(student)
    print("Press Enter to keep the current value.")

    name = input(f"New name [{student['name']}]: ").strip()
    section = input(f"New course/section [{student['section']}]: ").strip()
    average_text = input(f"New average [{student['average']:.2f}]: ").strip()

    if SEPARATOR in name or SEPARATOR in section:
        print(f"Update cancelled: please don't use the '{SEPARATOR}' character.")
        return
    if average_text:
        try:
            new_average = float(average_text)
            if not 0 <= new_average <= 100:
                print("Update cancelled: average must be from 0 to 100.")
                return
            student["average"] = new_average
        except ValueError:
            print("Update cancelled: the average must be a number.")
            return
    if name:
        student["name"] = name
    if section:
        student["section"] = section

    save_records(records)
    print("Student updated and saved:")
    show_student(student)


# ---------- Main menu ----------

def main():
    records = load_records()
    while True:
        print("\n=== Student Information File System ===")
        print("[1] Add student")
        print("[2] Display all students")
        print("[3] Search by ID")
        print("[4] Update student")
        print("[5] Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            add_student(records)
        elif choice == "2":
            display_all(records)
        elif choice == "3":
            search_by_id(records)
        elif choice == "4":
            update_student(records)
        elif choice == "5":
            print("Goodbye! Records are saved in students.txt.")
            break
        else:
            print("Invalid choice. Enter 1 to 5.")


main()