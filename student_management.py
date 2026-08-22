# import mysql.connector

# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Shreya@2105",
#     database="student_db"
# )

# cursor = db.cursor()

# name = input("Enter student name: ")
# age = int(input("Enter student age: "))
# course = input("Enter course: ")
# email = input("Enter email: ")

# query = """
# INSERT INTO students (name, age, course, email)
# VALUES (%s, %s, %s, %s)
# """
# values = (name, age, course, email)

# cursor.execute(query, values)
# db.commit()

# print("Student added successfully!")

# cursor.close()
# db.close()

#ADD STUDENT

# import mysql.connector

# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Shreya@2105",
#     database="student_db"
# )

# cursor = db.cursor()

# name = input("Enter student name: ")
# age = int(input("Enter student age: "))
# course = input("Enter course: ")
# email = input("Enter email: ")

# query = """
# INSERT INTO students (name, age, course, email)
# VALUES (%s, %s, %s, %s)
# """

# values = (name, age, course, email)

# cursor.execute(query, values)
# db.commit()

# print("Student added successfully!")

# cursor.close()
# db.close()

#VIEW STUDENT

# import mysql.connector

# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Shreya@2105",
#     database="student_db"
# )

# cursor = db.cursor()

# cursor.execute("SELECT * FROM students")

# students = cursor.fetchall()

# print("\n===== All Students =====")

# for student in students:
#     print(
#         f"ID: {student[0]} | "
#         f"Name: {student[1]} | "
#         f"Age: {student[2]} | "
#         f"Course: {student[3]} | "
#         f"Email: {student[4]}"
#     )

# cursor.close()
# db.close()

#SEARCH STUDENT

# import mysql.connector

# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Shreya@2105",
#     database="student_db"
# )

# cursor = db.cursor()

# student_id = int(input("Enter student ID: "))

# query = "SELECT * FROM students WHERE id = %s"

# cursor.execute(query, (student_id,))

# student = cursor.fetchone()

# if student:
#     print("\n===== Student Found =====")
#     print(f"ID: {student[0]}")
#     print(f"Name: {student[1]}")
#     print(f"Age: {student[2]}")
#     print(f"Course: {student[3]}")
#     print(f"Email: {student[4]}")
# else:
#     print("\nStudent not found!")

# cursor.close()
# db.close()

#DELETE STUDENT

# import mysql.connector

# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Shreya@2105",
#     database="student_db"
# )

# cursor = db.cursor()

# student_id = int(input("Enter student ID to delete: "))

# query = "DELETE FROM students WHERE id = %s"

# cursor.execute(query, (student_id,))
# db.commit()

# if cursor.rowcount > 0:
#     print("\nStudent deleted successfully!")
# else:
#     print("\nStudent not found!")

# cursor.close()
# db.close()

#UPDATE STUDENT

# import mysql.connector

# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Shreya@2105",
#     database="student_db"
# )

# cursor = db.cursor()

# student_id = int(input("Enter student ID to update: "))

# name = input("Enter new name: ")
# age = int(input("Enter new age: "))
# course = input("Enter new course: ")
# email = input("Enter new email: ")

# query = """
# UPDATE students
# SET name = %s, age = %s, course = %s, email = %s
# WHERE id = %s
# """

# values = (name, age, course, email, student_id)

# cursor.execute(query, values)
# db.commit()

# if cursor.rowcount > 0:
#     print("\nStudent updated successfully!")
# else:
#     print("\nStudent not found!")

# cursor.close()
# db.close()

# COMBINE ALL FUNCTIONALITIES INTO A MENU-DRIVEN PROGRAM

import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Shreya@2105",
    database="student_db"
)

cursor = db.cursor()


def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter course: ")
    email = input("Enter email: ")

    query = """
    INSERT INTO students (name, age, course, email)
    VALUES (%s, %s, %s, %s)
    """

    values = (name, age, course, email)

    cursor.execute(query, values)
    db.commit()

    print("\nStudent added successfully!\n")


def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\n===== All Students =====")

    if not students:
        print("No students found.")
    else:
        for student in students:
            print(
                f"ID: {student[0]} | "
                f"Name: {student[1]} | "
                f"Age: {student[2]} | "
                f"Course: {student[3]} | "
                f"Email: {student[4]}"
            )

    print()


def search_student():
    student_id = int(input("Enter student ID: "))

    query = "SELECT * FROM students WHERE id = %s"
    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    if student:
        print("\n===== Student Found =====")
        print(f"ID: {student[0]}")
        print(f"Name: {student[1]}")
        print(f"Age: {student[2]}")
        print(f"Course: {student[3]}")
        print(f"Email: {student[4]}\n")
    else:
        print("\nStudent not found!\n")


def update_student():
    student_id = int(input("Enter student ID to update: "))

    name = input("Enter new name: ")
    age = int(input("Enter new age: "))
    course = input("Enter new course: ")
    email = input("Enter new email: ")

    query = """
    UPDATE students
    SET name = %s, age = %s, course = %s, email = %s
    WHERE id = %s
    """

    values = (name, age, course, email, student_id)

    cursor.execute(query, values)
    db.commit()

    if cursor.rowcount > 0:
        print("\nStudent updated successfully!\n")
    else:
        print("\nStudent not found!\n")


def delete_student():
    student_id = int(input("Enter student ID to delete: "))

    query = "DELETE FROM students WHERE id = %s"
    cursor.execute(query, (student_id,))
    db.commit()

    if cursor.rowcount > 0:
        print("\nStudent deleted successfully!\n")
    else:
        print("\nStudent not found!\n")


while True:

    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("\nThank you for using Student Management System!")
        break

    else:
        print("\nInvalid choice! Please try again.\n")


cursor.close()
db.close()