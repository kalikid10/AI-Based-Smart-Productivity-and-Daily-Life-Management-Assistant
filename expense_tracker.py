from database import conn, cursor

def add_expense(category, amount, date):
    cursor.execute(
        "INSERT INTO expenses(category, amount, date) VALUES(?,?,?)",
        (category, amount, date)
    )

    conn.commit()

def get_expenses():
    cursor.execute("SELECT * FROM expenses")
    return cursor.fetchall()
