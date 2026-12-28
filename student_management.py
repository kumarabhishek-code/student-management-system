# Student Management System (Python + SQLite) - Project with Abhi
# CRUD operations on student records stored in a database:
# Add, View, Search, Update and Delete students.

import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    course TEXT NOT NULL,
    marks INTEGER NOT NULL
)
""")
conn.commit()

def add_student(name, course, marks):
    cursor.execute("INSERT INTO students (name, course, marks) VALUES (?, ?, ?)",
                   (name, course, marks))
    conn.commit()
    print(f"Added student: {name}")

def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    if not rows:
        print("No students found.")
        return
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Course: {row[2]} | Marks: {row[3]}")

def search_student(name):
    cursor.execute("SELECT * FROM students WHERE name LIKE ?", (f"%{name}%",))
    rows = cursor.fetchall()
    if not rows:
        print("No matching student.")
        return
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Course: {row[2]} | Marks: {row[3]}")

def update_marks(student_id, marks):
    cursor.execute("UPDATE students SET marks = ? WHERE id = ?", (marks, student_id))
    conn.commit()
    print("Marks updated." if cursor.rowcount else "Student ID not found.")

def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    print("Student deleted." if cursor.rowcount else "Student ID not found.")

def main():
    print("=== Student Management System ===")
    while True:
        print("\n1. Add  2. View  3. Search  4. Update marks  5. Delete  6. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_student(input("Name: ").strip(), input("Course: ").strip(),
                        int(input("Marks: ")))
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student(input("Search name: ").strip())
        elif choice == "4":
            view_students()
            update_marks(int(input("Student ID: ")), int(input("New marks: ")))
        elif choice == "5":
            view_students()
            delete_student(int(input("Student ID to delete: ")))
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Please choose 1 to 6.")

if __name__ == "__main__":
    main()
