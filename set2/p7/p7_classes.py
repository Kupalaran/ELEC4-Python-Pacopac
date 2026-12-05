# Name:     Pacopac Ace M.
# Section:  IV-BSIT A
# Activity: P7 - Student Management System with Classes
# Date:     2026-12-05


class Subject:
    def __init__(self, code, title, units):
        self.code = code
        self.title = title
        self.units = units

    def display(self):
        print(f"{self.code} - {self.title} ({self.units} units)")


class Student:
    school = "Your School Name"          # class variable: shared by all students

    def __init__(self, student_id, name, subject, grade):
        self.student_id = student_id
        self.name = name
        self.subject = subject           # a Subject object
        self.__grade = 0                 # private attribute (two underscores)
        self.set_grade(grade)            # reuse the validation below

    # Getter: the only way to read the private grade from outside
    def get_grade(self):
        return self.__grade

    # Setter: rejects invalid values, so the grade is always 0-100
    def set_grade(self, grade):
        if isinstance(grade, (int, float)) and not isinstance(grade, bool) and 0 <= grade <= 100:
            self.__grade = grade
            return True
        print(f"Invalid grade '{grade}' for {self.name}. Grade must be from 0 to 100.")
        return False

    def update_info(self, name=None, subject=None):
        if name:
            self.name = name
        if subject:
            self.subject = subject

    def display(self):
        print(f"[{self.student_id}] {self.name} | {self.subject.title} | "
              f"Grade: {self.__grade} | {Student.school}")


class Section:
    def __init__(self, name, adviser):
        self.name = name
        self.adviser = adviser
        self.students = []               # holds Student objects

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"\nSection {self.name} (Adviser: {self.adviser}) - "
              f"{len(self.students)} students")
        for student in self.students:
            student.display()


# ---------- Main program ----------

print("=== Student Management System - Your Name ===\n")

# Subject objects
python_subject = Subject("ELEC4", "Python Programming", 3)
node_subject = Subject("ELEC3", "Node.js Development", 3)
print("Subjects:")
python_subject.display()
node_subject.display()

# Three Student objects
s1 = Student("2023-001", "Juan Dela Cruz", python_subject, 88)
s2 = Student("2023-002", "Maria Santos", node_subject, 92)
s3 = Student("2023-003", "Pedro Reyes", python_subject, 79)

# A Section object holding the students (classes working together)
section = Section("BSIT IV-A", "Mr. Ferrer")
section.add_student(s1)
section.add_student(s2)
section.add_student(s3)

print("\n--- Before update ---")
section.list_students()

# Update one student
print("\n--- Updating Pedro Reyes ---")
s3.update_info(name="Pedro M. Reyes", subject=node_subject)
s3.set_grade(85)                         # valid: accepted
s3.set_grade(150)                        # invalid: rejected, grade stays 85
s3.set_grade("A")                        # invalid: rejected
print(f"Pedro's grade read through get_grade(): {s3.get_grade()}")

# Show that the private attribute can't be accessed directly
print("\n--- Trying to read s1.__grade directly ---")
try:
    print(s1.__grade)
except AttributeError:
    print("AttributeError: __grade is private. Use get_grade() instead.")
print(f"s1.get_grade() = {s1.get_grade()}")

print("\n--- After update ---")
section.list_students()