import sqlite3
# COURSE REGISTRATION DATABASE

# 1. Connect to database
conn = sqlite3.connect("course_registration.db")

# Enable foreign key enforcement in SQLite
#PRAGMA is a special SQLite command used to configure or inspect how the SQLite database behaves.
conn.execute("PRAGMA foreign_keys = ON")

cursor = conn.cursor()

# 2. CREATE TABLES

# Students table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        department TEXT NOT NULL
    )
""")

# Courses table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS courses (
        course_id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_code TEXT UNIQUE NOT NULL,
        course_name TEXT NOT NULL,
        credit_units INTEGER NOT NULL
    )
""")

# Enrollments table: connects students and courses
cursor.execute("""
    CREATE TABLE IF NOT EXISTS enrollments (
        enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        course_id INTEGER NOT NULL,

        FOREIGN KEY (student_id)  
            REFERENCES students(student_id),

        FOREIGN KEY (course_id)
            REFERENCES courses(course_id),

        UNIQUE (student_id, course_id)
    )
""")

conn.commit()

# 3. REGISTER STUDENTS

def register_student():
    name = input("Enter student name: ")
    email = input("Enter student email: ")
    department = input("Enter department: ")

    try:
        cursor.execute("""
            INSERT INTO students (name, email, department)
            VALUES (?, ?, ?)
        """, (name, email, department))

        conn.commit()
        print("Student registered successfully!")

    except sqlite3.IntegrityError as e:
        print("Registration failed:", e)


# 4. REGISTER COURSES

def register_course():
    course_code = input("Enter course code: ")
    course_name = input("Enter course name: ")
    credit_units = int(input("Enter credit units: "))

    try:
        cursor.execute("""
            INSERT INTO courses (course_code, course_name, credit_units)
            VALUES (?, ?, ?)
        """, (course_code, course_name, credit_units))

        conn.commit()
        print("Course registered successfully!")

    except sqlite3.IntegrityError as e:
        print("Registration failed:", e)

# 5. ENROLL A STUDENT IN A COURSE

def enroll_student():
    student_id = int(input("Enter student ID: "))
    course_id = int(input("Enter course ID: "))

    try:
        cursor.execute("""
            INSERT INTO enrollments (student_id, course_id)
            VALUES (?, ?)
        """, (student_id, course_id))

        conn.commit()
        print("Student enrolled successfully!")

    except sqlite3.IntegrityError as e:
        print("Enrollment failed:", e)

# 6. DISPLAY ALL STUDENTS

def display_students():
    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    print("\n--- REGISTERED STUDENTS ---")

    for student in students:
        print(student)

# 7. DISPLAY ALL COURSES

def display_courses():
    cursor.execute("SELECT * FROM courses")

    courses = cursor.fetchall()

    print("\n--- REGISTERED COURSES ---")

    for course in courses:
        print(course)

# 8. DEMONSTRATE TABLE RELATIONSHIP

def display_student_courses():
    student_id = int(input("Enter student ID: "))

    cursor.execute("""
        SELECT
            students.name,
            students.email,
            courses.course_code,
            courses.course_name,
            courses.credit_units

        FROM enrollments

        JOIN students
            ON enrollments.student_id = students.student_id

        JOIN courses
            ON enrollments.course_id = courses.course_id

        WHERE students.student_id = ?
    """, (student_id,))

    records = cursor.fetchall()

    print("\n--- STUDENT COURSE REGISTRATION ---")

    if records:
        for record in records:
            print(record)
    else:
        print("No course registrations found for this student.")

# 9. MENU

while True:

    print("\n===== COURSE REGISTRATION SYSTEM =====")
    print("1. Register Student")
    print("2. Register Course")
    print("3. Enroll Student in Course")
    print("4. Display All Students")
    print("5. Display All Courses")
    print("6. Display Student Courses")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        register_student()
    elif choice == "2":
        register_course()
    elif choice == "3":
        enroll_student()
    elif choice == "4":
        display_students()
    elif choice == "5":
        display_courses()
    elif choice == "6":
        display_student_courses()
    elif choice == "7":
        print("Exiting Course Registration System...")
        break
    else:
        print("Invalid choice. Try again.")

# 10. CLOSE DATABASE CONNECTION

cursor.close()
conn.close()
