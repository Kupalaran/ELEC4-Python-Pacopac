# Name:     Pacopac Ace M.
# Section:  IV-BSIT A
# Activity: P8 - Inheritance and Polymorphism
# Date:     2026-12-05


# ---------- Parent class ----------

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I'm {self.name}, {self.age} years old.")


# ---------- Child classes ----------

class Student(Person):                       # Student inherits from Person
    def __init__(self, name, age, course, year_level):
        super().__init__(name, age)          # let Person set name and age
        self.course = course                 # Student's own attributes
        self.year_level = year_level

    def introduce(self):                     # overrides Person.introduce()
        print(f"Hi, I'm {self.name}, a {self.year_level} {self.course} student, "
              f"{self.age} years old.")


class Teacher(Person):                       # Teacher inherits from Person
    def __init__(self, name, age, subject, years_teaching):
        super().__init__(name, age)
        self.subject = subject               # Teacher's own attributes
        self.years_teaching = years_teaching

    def introduce(self):                     # overrides Person.introduce()
        print(f"Good day! I'm {self.name}. I teach {self.subject} "
              f"and have been teaching for {self.years_teaching} years.")


class Staff(Person):                         # an extra child class
    def __init__(self, name, age, office):
        super().__init__(name, age)
        self.office = office

    def introduce(self):                     # overrides, but also reuses the parent's version
        super().introduce()
        print(f"   I work at the {self.office}.")


# ---------- Polymorphism ----------

print("=== Inheritance and Polymorphism ===\n")

people = [
    Student("Juan Dela Cruz", 21, "BSIT", "4th year"),
    Teacher("Mr. Santos", 35, "Python Programming", 8),
    Student("Maria Reyes", 20, "BSCS", "3rd year"),
    Staff("Ana Garcia", 29, "Registrar's Office"),
    Person("Pedro Cruz", 40),
]

# Same method call, different output depending on the object's class
for person in people:
    print(f"{type(person).__name__}:")
    person.introduce()
    print()


# How this program shows inheritance and polymorphism:
# Student, Teacher, and Staff inherit from Person, so they get its name and
# age attributes and its introduce() method without rewriting them. Each child
# calls super().__init__() to let Person set name and age, then adds its own
# attributes, like course for Student and subject for Teacher. Each child also
# overrides introduce() to print its own message. Polymorphism is shown in the
# loop: every object in the people list gets the same introduce() call, but
# Python runs the version that belongs to that object's class.