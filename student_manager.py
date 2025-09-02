import sqlite3

conn = sqlite3.connect('students.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    marks REAL
)
''')
conn.commit()

def add_student():
    roll_no = int(input("Enter roll number: "))
    name = input("Enter name: ")
    marks = float(input("Enter marks: "))
    cursor.execute("INSERT INTO students (roll_no, name, marks) VALUES (?, ?, ?)", (roll_no, name, marks))
    conn.commit()
    print("Student added successfully!")

def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    if not rows:
        print("No students found.")
    else:
        for row in rows:
            print(f"Roll No: {row[0]}, Name: {row[1]}, Marks: {row[2]}")

def update_student():
    roll_no = int(input("Enter roll number to update: "))
    new_marks = float(input("Enter new marks: "))
    cursor.execute("UPDATE students SET marks = ? WHERE roll_no = ?", (new_marks, roll_no))
    conn.commit()
    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found.")

def delete_student():
    roll_no = int(input("Enter roll number to delete: "))
    cursor.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))
    conn.commit()
    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found.")

def main_menu():
    while True:
        print("\nStudent Record Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student Marks")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Enter your choice: ")
        
        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            update_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main_menu()

conn.close()