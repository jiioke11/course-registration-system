# Course Registration System

A simple, menu-driven Course Registration System built with Python and SQLite. The application manages student records, course records, and student course enrolments using a relational database.

## Features

- Register new students.
- Register new courses.
- Enrol students in courses.
- Display all registered students.
- Display all available courses.
- Retrieve the courses registered by a particular student.
- Prevent duplicate student emails and course codes.
- Prevent a student from enrolling in the same course more than once.
- Enforce relationships between database tables using foreign keys.
- Handle database constraint errors.

## Technologies Used

- **Python** – Application logic and user interaction.
- **SQLite** – Relational database management.
- **SQL** – Database creation, insertion, retrieval, and table joins.

## Database Structure

The application uses three related tables:

### 1. Students

Stores student information.

| Column | Description |
|---|---|
| student_id | Primary key; automatically generated |
| name | Student's name |
| email | Student's email address; must be unique |
| department | Student's department |

### 2. Courses

Stores available course information.

| Column | Description |
|---|---|
| course_id | Primary key; automatically generated |
| course_code | Unique course code |
| course_name | Name of the course |
| credit_units | Number of credit units |

### 3. Enrollments

Connects students to the courses they register for.

| Column | Description |
|---|---|
| enrollment_id | Primary key; automatically generated |
| student_id | Foreign key referencing the Students table |
| course_id | Foreign key referencing the Courses table |

The Enrollments table establishes a **many-to-many relationship** between students and courses. A student can enrol in multiple courses, and each course can have multiple students.

A unique constraint on `student_id` and `course_id` prevents duplicate enrolments.

## Getting Started

### Prerequisites

- Python 3 installed on your computer.

No additional packages are required because SQLite support is provided by Python's built-in `sqlite3` module.

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/jiioke11/course-registration-system.git
   ```

2. Navigate into the project directory:

   ```bash
   cd course_registration system
   ```

3. Run the application:

   ```bash
   python main.py
   ```

The application automatically creates the `course_registration.db` database and its tables when it runs for the first time.

## How to Use

After running the application, a menu will appear:

```text
===== COURSE REGISTRATION SYSTEM =====
1. Register Student
2. Register Course
3. Enroll Student in Course
4. Display All Students
5. Display All Courses
6. Display Student Courses
7. Exit
```

Enter the corresponding number to perform an operation.

## Key Concepts Demonstrated

- Relational database design.
- Primary keys and foreign keys.
- One-to-many and many-to-many relationships.
- SQL CRUD operations.
- Parameterized SQL queries.
- SQLite foreign key enforcement.
- SQL JOIN operations.
- Exception handling with `sqlite3.IntegrityError`.

## Project Structure

```text
course-registration-database/
│
├── main.py
├── course_registration.db  (created automatically)
└── README.md
```

## Future Improvements

- Add functionality to update and delete student and course records.
- Introduce a graphical user interface.
- Add more detailed student and course search options.

## Author

Author: Marvellous Chijioke