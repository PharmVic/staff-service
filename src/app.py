import sqlite3

def get_staff():
    # Connect to SQLite database
    connection = sqlite3.connect("staff.db")
    cursor = connection.cursor()

    # SQL query
    cursor.execute("SELECT * FROM staff")
    staff_records = cursor.fetchall()

    connection.close()
    return staff_records

if __name__ == "__main__":
    records = get_staff()
    for staff in records:
        print(staff)
