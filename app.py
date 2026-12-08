
import streamlit as st
import sqlite3
# https://docs.python.org/3/library/sqlite3.html
import pandas as pd

# streamlit run app.py
# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Management System")
st.caption("Manage student records easily")

# -----------------------------
# Database Connection
# -----------------------------
def get_connection():
    return sqlite3.connect("students.db")


# Create Table
def create_table():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            course TEXT NOT NULL,
            marks INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# -----------------------------
# CRUD Functions
# -----------------------------

# Add Student
def add_student(name, email, course, marks):
    conn = get_connection()
    conn.execute("""
        INSERT INTO students (name, email, course, marks)
        VALUES (?, ?, ?, ?)
    """, (name, email, course, marks))
    
    conn.commit()
    conn.close()


# Get All Students

def get_students():
    conn = get_connection()
    cursor = conn.execute("""SELECT * FROM students""")
    students = cursor.fetchall()
    conn.close()
    return students


# Delete Student
def delete_student(student_id):
    conn = get_connection()
    conn.execute("DELETE FROM students WHERE id = ?",(student_id,))
    st.toast("Student Deleted successfully!", icon="❌")
    conn.commit()
    conn.close()


# Create database table
create_table()


# -----------------------------
# Sidebar Navigation
# -----------------------------
menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Student",
        "Update Student",
        "Delete Student"
    ]
)

# st.title(menu)

# -----------------------------
# Dashboard
# -----------------------------
if menu == "Dashboard":
    st.subheader("Dashboard")
    students = get_students()
    if (len(students) == 0):
        st.info("No student records available.")

    # for student in students:
    #     st.success(student)
    for index, student in enumerate(students):
        if(index%2 == 0):
            print(student[0])
            message = f"My name is {student[1]} and I got marks on {student[3]} and marks {student[4]}"
            st.success(message,title=student[1],icon="✅",)
        else:
            st.info(student,title=student[1],icon="👤",)



# -----------------------------
# Add Student
# -----------------------------
elif menu == "Add Student":
    st.subheader("Add New Student")
    with st.form("add_student_form",clear_on_submit=True):
        name = st.text_input("Student Name")
        email = st.text_input("Email")
        course = st.selectbox("Course", ["Python", "Java", "Angular", "Data Science", "GenAI"])
        marks = st.number_input("Marks",min_value=0,max_value=100,step=1)
        submitted = st.form_submit_button("Add Student")

        if submitted:
            add_student(name.strip(), email.strip(), course, int(marks))
            # https://getemoji.com/#objects
            st.toast("Student added successfully!", icon="✅")
            


# -----------------------------
# Update Student
# -----------------------------
elif menu == "Update Student":
    st.subheader("Update Student Details")
    students = get_students()

    

# -----------------------------
# Delete Student
# -----------------------------
elif menu == "Delete Student":
    st.subheader("Delete Student")
    students = get_students()
    if (len(students) == 0):
        st.info("No student records available.")

    for student in students:
        st.write(student)
        st.button("Delete",key=f"delete_{student[0]}",on_click=delete_student,args=(student[0],))
        
