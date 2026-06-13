from database import conn, cursor

def add_habit(habit, progress):
    cursor.execute(
        "INSERT INTO habits(habit, progress) VALUES(?,?)",
        (habit, progress)
    )

    conn.commit()

def get_habits():
    cursor.execute("SELECT * FROM habits")
    return cursor.fetchall()
