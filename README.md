# ELEC 4 – Python Programming

**Name:** Pacopac, Ace M.
**Section:** IV-BSIT A
**Course:** ELEC 4 – Python Programming

---

## Repository Description

This repository holds my Python activities for the ELEC 4 self-paced assignment. Each activity has its own folder with the source code and screenshots of the program running.

---

## Set 1 – Python Fundamentals

| Activity | Description | Folder |
| --- | --- | --- |
| P1 – Student Grade Calculator | Menu program that reads subject grades, validates them (0–100), and shows the average, highest, lowest, and pass/fail status using user-defined functions. | [Open P1](set1/p1) |
| P2 – Custom Module: student_utils | A reusable module with grade functions, imported by a main program using both import styles plus the built-in `datetime` module. | [Open P2](set1/p2) |
| P3 – Student Record Manager | Menu program to add, remove, search, and display students, using a list for display/search and a set to block duplicate names. | [Open P3](set1/p3) |
| P4 – Safe Menu Program | Menu program that divides numbers and opens files safely using `try`, `except`, `else`, and `finally`. | [Open P4](set1/p4) |

---

## Set 2 – Files, Recursion, and OOP

| Activity | Description | Folder |
| --- | --- | --- |
| P5 – Student Information File System | Menu program to add, display, search by ID, and update students. Records are saved to `students.txt` using `with open()`, and bad input is handled with exceptions. | [Open P5](set2/p5) |
| P6 – Recursion Toolkit | Menu program with recursive factorial, Fibonacci, sum of 1 to n, and list search functions, each with a base case and no loops. | [Open P6](set2/p6) |
| P7 – Student Management System with Classes | `Subject`, `Student`, and `Section` classes working together, with a private grade protected by a getter and a validating setter. | [Open P7](set2/p7) |
| P8 – Inheritance and Polymorphism | A `Person` parent class with `Student`, `Teacher`, and `Staff` child classes that use `super()` and override `introduce()`. | [Open P8](set2/p8) |

---

## How to Run the Activities

1. Install Python 3 and Git.
2. Clone this repository:
   ```bash
   git clone https://github.com/Kupalaran/ELEC4-Python-Pacopac.git
   ```
3. Go into the repository folder:
   ```bash
   cd ELEC4-Python-Pacopac
   ```
4. Make sure you are on `main` (merged sets) or switch to a set branch:
   ```bash
   git switch main
   ```
5. Run an activity using the commands below (use `python3` instead of `python` on macOS).

**Set 1 commands:**

```bash
# P1 - Student Grade Calculator
python set1/p1/p1_grade_calculator.py

# P2 - Custom Module (main program)
python set1/p2/p2_main.py

# P2 - Module self-test (optional)
python set1/p2/student_utils.py

# P3 - Student Record Manager
python set1/p3/p3_record_manager.py

# P4 - Safe Menu Program
cd set1/p4
python p4_exceptions.py
```

**Set 2 commands:**

```bash
# P5 - Student Information File System (reads/writes set2/p5/students.txt)
python set2/p5/p5_system.py

# P6 - Recursion Toolkit
python set2/p6/p6_recursion.py

# P7 - Student Management System with Classes
python set2/p7/p7_classes.py

# P8 - Inheritance and Polymorphism
python set2/p8/p8_inheritance.py
```

**Note:** P4 must be run from inside its own folder so it can find `sample.txt`. P5 finds `students.txt` next to its own script, so it can be run from any folder. Keep any data files in the same folder as the activity that uses them.

---

## Screenshots

### P1 – Student Grade Calculator
![P1 output](set1/p1/screenshots/p1-sample-screenshot.png)

### P2 – Custom Module: student_utils
![P2 output](set1/p2/screenshots/P2_screenshot_function.png)

### P3 – Student Record Manager
![P3 output](set1/p3/screenshots/add.png)

### P4 – Safe Menu Program
![P4 output](set1/p4/screenshots/P4_screenshot.png)

### P5 – Student Information File System
![P5 add student](set2/p5/screenshots/add_student.png)
![P5 display students](set2/p5/screenshots/Display_student.png)
![P5 search by ID](set2/p5/screenshots/Search_id.png)
![P5 update student](set2/p5/screenshots/Update-Student.png)

### P6 – Recursion Toolkit
![P6 factorial](set2/p6/screenshots/Factorial.png)
![P6 Fibonacci](set2/p6/screenshots/Fibonacci.png)
![P6 sum of numbers](set2/p6/screenshots/Sum_of_num.png)
![P6 search list](set2/p6/screenshots/Search_list.png)

### P7 – Student Management System with Classes
![P7 output](set2/p7/screenshots/output.png)

### P8 – Inheritance and Polymorphism
![P8 output](set2/p8/screenshots/output.png)

---

## Technologies Used

- Python 3
- Built-in modules: `datetime`, `os`
- File handling (`with open()`), recursion, and object-oriented programming (classes, encapsulation, inheritance, polymorphism)
- Git and GitHub (branches, commits, pull requests)
- Visual Studio Code

---

**Submitted by:** Pacopac, Ace M.

**Section:** IV-BSIT A
