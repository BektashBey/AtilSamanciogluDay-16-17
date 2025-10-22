import sqlite3
import os

DB_NAME = "students.db"

# 1️⃣ Veritabanını silmeden önce kapalı olduğundan emin ol
def reset_database():
    if os.path.exists(DB_NAME):
        try:
            os.remove(DB_NAME)
            print("Eski veritabanı silindi.")
        except PermissionError:
            print("Veritabanı başka bir işlem tarafından kullanılıyor! Kapatıp tekrar deneyin.")

# 2️⃣ Yeni veritabanı oluştur
def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    return conn, cursor

# 3️⃣ Tabloları oluştur
def create_tables(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Students(
        id INTEGER PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        age INTEGER,
        email VARCHAR(100) UNIQUE,
        city VARCHAR(100)
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Courses(
        id INTEGER PRIMARY KEY,
        course_name VARCHAR(100) NOT NULL,
        instructor TEXT,
        credits INTEGER
    )
    ''')

# 4️⃣ Örnek veriler ekle
def insert_sample_data(cursor):
    students = [
        (1, 'Alice Johnson', 20, 'alice@gmail.com', 'New York'),
        (2, 'Bob Smith', 19, 'bob@gmail.com', 'Chicago'),
        (3, 'Carol White', 21, 'carol@gmail.com', 'Boston'),
        (4, 'David Brown', 20, 'david@gmail.com', 'New York'),
        (5, 'Emma Davis', 22, 'emma@gmail.com', 'Seattle')
    ]
    cursor.executemany("INSERT INTO Students VALUES (?,?,?,?,?)", students)

    courses = [
        (1,'Python Programming', 'Dr. Anderson', 3),
        (2,'Web Development', 'Prof. Wilson', 4),
        (3,'Data Science', 'Dr. Taylor', 3),
        (4,'Mobile Apps', 'Prof. Garcia', 2),
    ]
    cursor.executemany("INSERT INTO Courses VALUES (?,?,?,?)", courses)

    print("Sample data inserted successfully")

def basic_sql_operations(cursor):
    # SELECT ALL
    print("------------ Select All ------------")
    cursor.execute("SELECT * FROM Students")
    records = cursor.fetchall()
    for row in records:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, E-mail: {row[3]}, City: {row[4]}")

    # 2 SELECT Columns
    print("------------ Select Columns ------------")
    cursor.execute("SELECT name,age FROM Students")
    records = cursor.fetchall()
    print(records)

     # 3 WHERE clause
    print("------------ Where clause ------------")
    cursor.execute("SELECT * FROM Students WHERE age = 20")
    records = cursor.fetchall()
    for row in records:
        print(row)

    # 4 WHERE with string
    print("------------ Where clause string ------------")
    cursor.execute("SELECT * FROM Students WHERE city = 'New York'")
    records = cursor.fetchall()
    for row in records:
        print(row)

    # 5 ORDER BY
    print("------------ Order by ------------")
    cursor.execute("SELECT * FROM Students ORDER BY age")
    records = cursor.fetchall()
    for row in records:
        print(row)

    # 5 LIMIT
    print("------------ Limit by 3 ------------")
    cursor.execute("SELECT * FROM Students LIMIT 3")
    records = cursor.fetchall()
    for row in records:
        print(row)
def sql_update_delete_insert_operations(conn,cursor):
    # Insert
    cursor.execute("INSERT INTO Students VALUES (6, 'Frank Miller',23,'frank@gmail.com','Miami')")
    conn.commit()

    # Update
    cursor.execute("UPDATE Students SET age = 24 WHERE id = 6")
    conn.commit()

    # Delete
    cursor.execute("DELETE FROM Students WHERE id = 6")
    conn.commit()

def aggregate_functions(cursor):
    # Count
    print("----------Aggregate functions Count----------")
    cursor.execute("SELECT COUNT(*) FROM Students")
    result = cursor.fetchall()
    print(result[0][0])

    # Average 
    print("----------Aggregate functions Average----------")
    cursor.execute("SELECT AVG(age) FROM Students")
    result = cursor.fetchall()
    print(result[0][0])

    # Max-Min
    print("----------Aggregate functions MAX-MIN----------")
    cursor.execute("SELECT MAX(age), MIN(age) FROM Students")
    result = cursor.fetchall()
    print(result[0])

    #Group by
    print("----------Aggregate functions Group by----------")
    cursor.execute("SELECT city,COUNT(*) FROM Students GROUP BY city")
    result = cursor.fetchall()
    print(result)

# 5️⃣ Ana fonksiyon
def main():
    reset_database()   # Veritabanını temizle
    conn, cursor = create_database()  # Yeni veritabanı oluştur

    try:
        create_tables(cursor)         # Tabloları oluştur
        insert_sample_data(cursor)    # Veri ekle
        basic_sql_operations(cursor)
        sql_update_delete_insert_operations(conn,cursor)
        aggregate_functions(cursor)
        conn.commit()                 # Kaydet
        print("Veritabanı başarıyla oluşturuldu ve veriler eklendi.")
    except sqlite3.Error as e:
        print("SQLite Hatası:", e)
    finally:
        conn.close()                  # Bağlantıyı kapat

if __name__ == "__main__":
    main()
