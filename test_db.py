import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table with grade column
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    name TEXT,
    roll_no INTEGER PRIMARY KEY,
    department TEXT,
    age INTEGER,
    mobile TEXT,
    marks INTEGER,
    grade TEXT
)
""")
conn.commit()


# Insert sample data
def clear_and_insert_data():
    students = [
        {"name":"yaswanth","roll_no":101,"department":"cse","age":19,"mobile":"7416351529","marks":90},
        {"name":"abhi","roll_no":102,"department":"eee","age":19,"mobile":"4416351529","marks":60},
        {"name":"guna","roll_no":103,"department":"ece","age":19,"mobile":"5416351529","marks":80}
    ]

    cursor.execute("DELETE FROM students")

    for s in students:
        cursor.execute("""
        INSERT INTO students (name, roll_no, department, age, mobile, marks, grade)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (s["name"], s["roll_no"], s["department"], s["age"], s["mobile"], s["marks"], None))

    conn.commit()


def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    print("\nAll Students:")
    print("-" * 90)
    print(f"{'Name':<12}{'Roll':<8}{'Dept':<10}{'Age':<5}{'Mobile':<15}{'Marks':<8}{'Grade':<10}")
    print("-" * 90)

    for row in rows:
        grade = row[6] if row[6] else "N/A"
        print(f"{row[0]:<12}{row[1]:<8}{row[2]:<10}{row[3]:<5}{row[4]:<15}{row[5]:<8}{grade:<10}")


# ✅ FIXED SEARCH FUNCTION
def search_student():
    name = input("Enter student name to search: ").strip().lower()

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    found = False

    for row in rows:
        if row[0].strip().lower() == name:
            print("\nStudent Found:")
            print(row)
            found = True

    if not found:
        print("Student not found")


def add_student():
    name = input("Enter name: ")
    roll = int(input("Enter roll number: "))
    dept = input("Enter department: ")
    age = int(input("Enter age: "))
    mobile = input("Enter mobile number: ")
    marks = int(input("Enter marks: "))

    cursor.execute("""
    INSERT INTO students (name, roll_no, department, age, mobile, marks, grade)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, roll, dept, age, mobile, marks, None))

    conn.commit()
    print("Student added successfully")


def update_marks():
    roll = int(input("Enter roll number to update marks: "))
    marks = int(input("Enter new marks: "))

    cursor.execute("UPDATE students SET marks = ? WHERE roll_no = ?", (marks, roll))
    conn.commit()
    print("Marks updated successfully")


def delete_student():
    roll = int(input("Enter roll number to delete student: "))

    cursor.execute("DELETE FROM students WHERE roll_no = ?", (roll,))
    conn.commit()
    print("Student deleted successfully")


def assign_grades():
    cursor.execute("SELECT roll_no, marks FROM students")
    data = cursor.fetchall()

    for roll, marks in data:
        if marks < 40:
            grade = "Fail"
        elif marks <= 60:
            grade = "C"
        elif marks <= 80:
            grade = "B"
        else:
            grade = "A"

        cursor.execute("UPDATE students SET grade = ? WHERE roll_no = ?", (grade, roll))

    conn.commit()
    print("Grades assigned successfully")


def main_menu():
    clear_and_insert_data()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. View All Students")
        print("2. Search Student")
        print("3. Add New Student")
        print("4. Update Student Marks")
        print("5. Delete Student")
        print("6. Assign Grades")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_students()
        elif choice == "2":
            search_student()
        elif choice == "3":
            add_student()
        elif choice == "4":
            update_marks()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            assign_grades()
        elif choice == "7":
            print("Exiting program... Goodbye!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main_menu()