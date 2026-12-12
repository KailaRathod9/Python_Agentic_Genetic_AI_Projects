import mysql.connector


# ============================================================
# 1. DATABASE CONNECTION
# ============================================================

def get_connection():
    """
    Creates and returns a connection to MySQL database.
    """

    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="student_db"
    )


# ============================================================
# 2. CREATE STUDENTS TABLE
# ============================================================

def create_table():
    """
    Creates STUDENTS table if it doesn't already exist.
    """

    # Get database connection
    connection = get_connection()

    # Create cursor to execute SQL
    cursor = connection.cursor()

    # SQL query
    query = """
        CREATE TABLE IF NOT EXISTS students (
            ID INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
            NAME VARCHAR(100) NOT NULL,
            COURSE VARCHAR(100) NOT NULL,
            FEE DECIMAL(10,2) NOT NULL
        )
    """

    # Execute CREATE TABLE query
    cursor.execute(query)

    # Save changes
    connection.commit()

    # Close cursor
    cursor.close()

    # Close connection
    connection.close()

    print("Table created successfully")


# ============================================================
# 3. CREATE / INSERT STUDENT
# ============================================================

def create_student(student):
    """
    Inserts one student into the database.
    """

    # Connect to database
    connection = get_connection()

    # Create cursor
    cursor = connection.cursor()

    # SQL INSERT query
    # %s are placeholders for values
    query = """
        INSERT INTO students (NAME, COURSE, FEE)
        VALUES (%s, %s, %s)
    """

    # Execute query with values from Pydantic object
    cursor.execute(
        query,
        (
            student.name,
            student.course,
            student.fee
        )
    )

    # Save INSERT
    connection.commit()

    # Close cursor
    cursor.close()

    # Close connection
    connection.close()

    # Return response
    return {
        "success": True,
        "message": "Student created successfully",
        "data": student
    }


# ============================================================
# 4. GET ALL STUDENTS
# ============================================================

def get_students():
    """
    Fetches all students from the database.
    """

    # Connect to database
    connection = get_connection()

    # dictionary=True means each row comes as a dictionary
    cursor = connection.cursor(dictionary=True)

    # SELECT query
    query = "SELECT * FROM students"

    # Execute query
    cursor.execute(query)

    # Get all records
    students = cursor.fetchall()

    # Close cursor
    cursor.close()

    # Close connection
    connection.close()

    # Return records
    return {
        "success": True,
        "message": "Students fetched successfully",
        "data": students
    }


# ============================================================
# 5. GET STUDENT BY ID
# ============================================================

def get_student_by_id(student_id):
    """
    Fetches one student using ID.
    """

    # Connect to database
    connection = get_connection()

    # dictionary=True gives JSON-friendly dictionary
    cursor = connection.cursor(dictionary=True)

    # SQL query
    query = """
        SELECT *
        FROM students
        WHERE ID = %s
    """

    # Execute query
    # (student_id,) is a tuple containing one value
    cursor.execute(query, (student_id,))

    # fetchone() gets only one record
    student = cursor.fetchone()

    # Close resources
    cursor.close()
    connection.close()

    # Student not found
    if student is None:
        return {
            "success": False,
            "message": "Student not found",
            "data": None
        }

    # Student found
    return {
        "success": True,
        "message": "Student fetched successfully",
        "data": student
    }


# ============================================================
# 6. DELETE STUDENT BY ID
# ============================================================

def delete_student_by_id(student_id):
    """
    Deletes a student using ID.
    """

    # Connect
    connection = get_connection()

    # Create cursor
    cursor = connection.cursor()

    # DELETE query
    query = """
        DELETE FROM students
        WHERE ID = %s
    """

    # Execute DELETE
    cursor.execute(query, (student_id,))

    # Number of rows affected
    deleted_rows = cursor.rowcount

    # Save DELETE
    connection.commit()

    # Close resources
    cursor.close()
    connection.close()

    # Check whether student existed
    if deleted_rows == 0:
        return {
            "success": False,
            "message": "Student not found"
        }

    return {
        "success": True,
        "message": "Student deleted successfully"
    }


# ============================================================
# 7. UPDATE STUDENT
# ============================================================

def update_student(student_id, student):
    """
    Updates name, course and fee of an existing student.
    """

    # Connect
    connection = get_connection()

    # Create cursor
    cursor = connection.cursor()

    # UPDATE query
    query = """
        UPDATE students
        SET NAME = %s,
            COURSE = %s,
            FEE = %s
        WHERE ID = %s
    """

    # Execute UPDATE
    cursor.execute(
        query,
        (
            student.name,
            student.course,
            student.fee,
            student_id
        )
    )

    # Check whether a record was updated
    updated_rows = cursor.rowcount

    # Save changes
    connection.commit()

    # Close resources
    cursor.close()
    connection.close()

    # Student doesn't exist
    if updated_rows == 0:
        return {
            "success": False,
            "message": "Student not found"
        }

    return {
        "success": True,
        "message": "Student updated successfully"
    }