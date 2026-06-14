# Student Management System (Python)

A simple command-line Student Management System built using Python and CSV file handling. This project allows users to store, manage, and analyze student records through a menu-driven interface.

## Features

- Add new students
- Prevent duplicate roll numbers
- View all student records
- Search student by roll number
- Find the class topper
- Calculate average marks
- Persistent data storage using CSV files
- Input validation for roll numbers and marks

## Technologies Used

- Python 3
- CSV Module
- File Handling
- Dictionaries
- Lists
- Sets

## Project Structure

```text
Student-Management-System/
│
├── main.py
├── students.csv
└── README.md
```

## Data Format

Student records are stored in `students.csv`:

```csv
roll,name,marks
101,John,85
102,Alice,92
103,Bob,78
```

## Menu Options

```text
1. Add a new student
2. View all students
3. Search student (by roll number)
4. Find topper
5. Calculate average
6. Exit program
```

## Concepts Practiced

This project demonstrates:

- Functions
- Lists and Dictionaries
- Sets
- File Handling
- CSV Operations
- Exception Handling
- Menu-Driven Programming
- Basic Data Validation

## Sample Output

```text
Student Added:
Roll No = 101
Name = John
Marks = 85
```

```text
Topper: 102 | Alice | 92
```

## Future Improvements

- Update student details
- Delete student records
- Sort students by marks
- Export reports
- GUI version using Tkinter
- Database integration using SQLite/MySQL

## Author

**Mohammed Anas Suffian**

---

This project was built to practice Python fundamentals, file handling, data structures, and problem-solving through a real-world mini project.
