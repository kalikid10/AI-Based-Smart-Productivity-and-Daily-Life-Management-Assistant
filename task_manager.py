
from database import conn

def add_task(title, deadline, priority):
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO tasks (title, deadline, priority, status) VALUES (?, ?, ?, ?)",
        (title, deadline, priority, "Pending")
    )
    conn.commit()

def get_tasks():
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks")
    return cur.fetchall()

def complete_task(task_id):
    cur = conn.cursor()
    cur.execute(
        "UPDATE tasks SET status = ? WHERE id = ?",
        ("Completed", task_id)
    )
    conn.commit()
