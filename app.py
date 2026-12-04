import streamlit as st
import sqlite3
import pandas as pd

# --------------------------------
# DATABASE CONNECTION
# --------------------------------

conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

# --------------------------------
# CREATE TABLE
# --------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    course TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

conn.commit()


# --------------------------------
# STREAMLIT PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Record Management System")
st.write("Manage student records using Streamlit and SQLite3.")

st.divider()


# --------------------------------
# SIDEBAR MENU
# --------------------------------

menu = st.sidebar.selectbox(
    "Select Operation",
    ["View Students", "Add Student", "Update Student", "Delete Student"]
)


# ================================================
# 1. CREATE - ADD STUDENT
# ================================================

if menu == "Add Student":

    st.subheader("➕ Add New Student")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")
        age = st.number_input("Age", min_value=1, max_value=100, step=1)
        course = st.text_input("Course")
        email = st.text_input("Email")

        submit = st.form_submit_button("Add Student")

        if submit:

            if name and course and email:

                cursor.execute("""
                INSERT INTO students (name, age, course, email)
                VALUES (?, ?, ?, ?)
                """, (name, age, course, email))

                conn.commit()

                st.success("Student added successfully!")

            else:
                st.error("Please fill all the fields.")


# ================================================
# 2. READ - VIEW STUDENTS
# ================================================

elif menu == "View Students":

    st.subheader("📋 All Student Records")

    cursor.execute("SELECT * FROM students")

    data = cursor.fetchall()

    if data:

        df = pd.DataFrame(
            data,
            columns=["ID", "Name", "Age", "Course", "Email"]
        )

        st.dataframe(df, use_container_width=True)

        st.info(f"Total Students: {len(data)}")

    else:
        st.warning("No student records found.")


# ================================================
# 3. UPDATE - UPDATE STUDENT
# ================================================

elif menu == "Update Student":

    st.subheader("✏️ Update Student Record")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:

        student_dict = {
            f"{s[0]} - {s[1]}": s for s in students
        }

        selected_student = st.selectbox(
            "Select Student",
            list(student_dict.keys())
        )

        student = student_dict[selected_student]

        with st.form("update_student_form"):

            name = st.text_input("Student Name", value=student[1])

            age = st.number_input(
                "Age",
                min_value=1,
                max_value=100,
                value=student[2]
            )

            course = st.text_input("Course", value=student[3])

            email = st.text_input("Email", value=student[4])

            submit = st.form_submit_button("Update Student")

            if submit:

                if name and course and email:

                    cursor.execute("""
                    UPDATE students
                    SET name = ?, age = ?, course = ?, email = ?
                    WHERE id = ?
                    """, (name, age, course, email, student[0]))

                    conn.commit()

                    st.success("Student record updated successfully!")

                else:
                    st.error("Please fill all the fields.")

    else:
        st.warning("No student records available to update.")


# ================================================
# 4. DELETE - DELETE STUDENT
# ================================================

elif menu == "Delete Student":

    st.subheader("🗑️ Delete Student Record")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:

        student_dict = {
            f"{s[0]} - {s[1]}": s for s in students
        }

        selected_student = st.selectbox(
            "Select Student to Delete",
            list(student_dict.keys())
        )

        student = student_dict[selected_student]

        st.write("### Student Details")

        st.write("**ID:**", student[0])
        st.write("**Name:**", student[1])
        st.write("**Age:**", student[2])
        st.write("**Course:**", student[3])
        st.write("**Email:**", student[4])

        if st.button("Delete Student", type="primary"):

            cursor.execute(
                "DELETE FROM students WHERE id = ?",
                (student[0],)
            )

            conn.commit()

            st.success("Student deleted successfully!")

            st.rerun()

    else:
        st.warning("No student records available to delete.")


# --------------------------------
# CLOSE DATABASE CONNECTION
# --------------------------------
