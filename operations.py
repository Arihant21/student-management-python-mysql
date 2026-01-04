from db import get_connection

def add_student(student):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = "INSERT INTO students (name, age, course) VALUES (%s, %s, %s)"
        cursor.execute(query, (student.name, student.age, student.course))
        conn.commit()
        print("Student added successfully")
    except ValueError:
        print("Invalid input")    
    except Exception as e:
        print("Database Error:", e)
    finally:
        cursor.close()
        conn.close()    


def view_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)


def update_student(student_id, course):
    conn = get_connection()
    cursor = conn.cursor()
    query = "UPDATE students SET course=%s WHERE id=%s"
    cursor.execute(query, (course, student_id))
    conn.commit()
    print("Student updated")


def delete_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=%s", (student_id,))
    conn.commit()
    print("Student deleted")
