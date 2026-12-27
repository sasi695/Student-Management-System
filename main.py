
import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")
conn.commit()


def get_valid_age():
    while True:
        age = input("Enter student age: ")

        if age.isdigit() and int(age) > 0:
            return int(age)

        print("Invalid age! Please enter a positive number.")


def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    age = get_valid_age()
    course = input("Enter student course: ").strip()

    if not course:
        print("Course cannot be empty!")
        return

    cursor.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )
    conn.commit()

    print("Student added successfully!")



def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if not students:
        print("No student records found.")
    else:
        for student in students:
            print(student)


def search_student():
    student_id = input("Enter student ID: ")
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    student = cursor.fetchone()

    if student:
        print(student)
    else:
        print("Student not found.")


def delete_student():
    student_id = input("Enter student ID to delete: ")
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found.")



def update_student():
    student_id = input("Enter student ID to update: ")

    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    student = cursor.fetchone()

    if student:
        name = input("Enter new name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        age = get_valid_age()
        course = input("Enter new course: ").strip()

        if not course:
            print("Course cannot be empty!")
            return

        cursor.execute("""
            UPDATE students
            SET name = ?, age = ?, course = ?
            WHERE id = ?
        """, (name, age, course, student_id))

        conn.commit()
        print("Student updated successfully!")
    else:
        print("Student not found.")

while True:
    
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        update_student()
    elif choice == "6":
        break
    else:
        print("Invalid choice. Try again.")

conn.close()


