
# Student Result Management System

A beginner-level Python project built using Object-Oriented Programming (OOP). This console-based application helps manage student records, store subject marks, calculate results, assign grades, identify the topper, and sort students by percentage.

## Features

- **Add Student:** Enter student ID, name, and marks in three subjects.
- **View Students:** Display all registered students and their subject marks.
- **Search Student:** Find a student using their ID.
- **Calculate Result:** Calculate total marks and percentage.
- **Grade Calculation:** Assign grades based on the student's percentage.
- **Show Topper:** Identify the student with the highest percentage.
- **Sort Students:** Display students in descending order of percentage.
- **Exit:** Close the application.

## Subjects

The system currently includes three subjects:

- Physics
- Mathematics
- Computer Science

Each subject carries 100 marks, making the total marks 300.

## Grading Criteria

| Percentage | Grade |
|---|---|
| 90% and above | A+ |
| 80% – 89% | A |
| 70% – 79% | B |
| 60% – 69% | C |
| 50% – 59% | D |
| Below 50% | F |

*Note: These are illustrative grading criteria used in this project.*

## Python Concepts Used

- Classes and Objects
- `__init__()` constructor
- Instance attributes (`self`)
- Methods
- Lists
- Nested Dictionaries
- Conditional Statements
- For Loops
- User Input and Output
- Dictionary Access and Updates
- Functions
- Built-in `sorted()` function
- Sorting with a custom key function

## Project Structure

```text
Student-Result-Management-System/
│
└── main.py
```

## How to Run

1. Make sure Python is installed on your computer.
2. Clone or download this repository.
3. Open the project folder in VS Code or another Python editor.
4. Run the following command in the terminal:

```bash
python main.py
```

5. Select an option from the menu to use the system.

## Learning Purpose

This project was developed as a practical exercise to improve my understanding of Python fundamentals, especially lists, dictionaries, functions, sorting, and Object-Oriented Programming.

While building it, I practised organizing student information, accessing nested data, calculating results, and solving problems through code.

## Future Improvements

- Add marks validation (0–100).
- Prevent duplicate student IDs.
- Add student record updating and deletion.
- Calculate results automatically.
- Store records permanently using file handling or a database.
- Improve the user interface.

---

**Developed as part of my Python learning journey.**
