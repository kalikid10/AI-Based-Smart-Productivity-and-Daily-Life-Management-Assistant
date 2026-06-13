import streamlit as st
import pandas as pd
import plotly.express as px

from modules.task_manager import add_task, get_tasks, complete_task
from modules.expense_tracker import add_expense, get_expenses
from modules.habit_tracker import add_habit, get_habits
from modules.mood_analysis import save_mood
from modules.recommendation import get_ai_recommendation

st.set_page_config(page_title="AI Productivity Assistant", layout="wide")

st.title("AI-Based Smart Productivity Assistant")

menu = st.sidebar.selectbox(
    "Select Module",
    [
        "Dashboard",
        "Task Manager",
        "Expense Tracker",
        "Habit Tracker",
        "Mood Analysis"
    ]
)

# ================= DASHBOARD =================

if menu == "Dashboard":

    st.header("Dashboard")

    recommendation = get_ai_recommendation()
    st.success(recommendation)

    # TASKS
    st.subheader("Tasks Overview")

    tasks = get_tasks()

    if tasks:

        task_df = pd.DataFrame(
            tasks,
            columns=["ID", "Title", "Deadline", "Priority", "Status"]
        )

        st.dataframe(task_df, use_container_width=True)

        completed = len(task_df[task_df["Status"] == "Completed"])
        pending = len(task_df[task_df["Status"] == "Pending"])
        total_tasks = len(task_df)

        if total_tasks > 0:
            completion_percentage = int((completed / total_tasks) * 100)
        else:
            completion_percentage = 0

        fig = px.pie(
            names=["Completed", "Pending"],
            values=[completed, pending],
            title="Task Completion Status"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Task Progress")

        st.progress(completion_percentage / 100)

        st.success(f"{completion_percentage}% Tasks Completed")

    else:
        st.info("No tasks available")

    # EXPENSES
    st.subheader("Expense Overview")

    expenses = get_expenses()

    if expenses:

        expense_df = pd.DataFrame(
            expenses,
            columns=["ID", "Category", "Amount", "Date"]
        )

        st.dataframe(expense_df, use_container_width=True)

        expense_chart = px.pie(
            expense_df,
            names='Category',
            values='Amount',
            title='Expense Distribution'
        )

        st.plotly_chart(expense_chart, use_container_width=True)

    else:
        st.info("No expenses available")

    # HABITS
    st.subheader("Habit Progress")

    habits = get_habits()

    if habits:

        habit_df = pd.DataFrame(
            habits,
            columns=["ID", "Habit", "Progress"]
        )

        st.dataframe(habit_df, use_container_width=True)

        habit_chart = px.bar(
            habit_df,
            x="Habit",
            y="Progress",
            title="Habit Progress"
        )

        st.plotly_chart(habit_chart, use_container_width=True)

    else:
        st.info("No habits available")

# ================= TASK MANAGER =================

elif menu == "Task Manager":

    st.header("Task Manager")

    title = st.text_input("Task Title")
    deadline = st.date_input("Deadline")
    priority = st.selectbox("Priority", ["High", "Medium", "Low"])

    if st.button("Add Task"):
        add_task(title, str(deadline), priority)
        st.success("Task Added Successfully")
        st.rerun()

    tasks = get_tasks()

    if tasks:

        df = pd.DataFrame(
            tasks,
            columns=["ID", "Title", "Deadline", "Priority", "Status"]
        )

        st.dataframe(df, use_container_width=True)

        st.subheader("Mark Task as Completed")

        pending_tasks = df[df["Status"] == "Pending"]

        if not pending_tasks.empty:

            task_id = st.selectbox(
                "Select Task ID",
                pending_tasks["ID"]
            )

            if st.button("Complete Task"):
                complete_task(task_id)
                st.success("Task marked as completed")
                st.rerun()

        else:
            st.success("All tasks completed")

# ================= EXPENSE TRACKER =================

elif menu == "Expense Tracker":

    st.header("Expense Tracker")

    category = st.text_input("Expense Category")
    amount = st.number_input("Amount")
    date = st.date_input("Expense Date")

    if st.button("Add Expense"):
        add_expense(category, amount, str(date))
        st.success("Expense Added")
        st.rerun()

    expenses = get_expenses()

    if expenses:

        df = pd.DataFrame(
            expenses,
            columns=["ID", "Category", "Amount", "Date"]
        )

        st.dataframe(df, use_container_width=True)

        fig = px.pie(
            df,
            names='Category',
            values='Amount',
            title='Expense Distribution'
        )

        st.plotly_chart(fig, use_container_width=True)

# ================= HABIT TRACKER =================

elif menu == "Habit Tracker":

    st.header("Habit Tracker")

    habit = st.text_input("Habit Name")
    progress = st.slider("Progress", 0, 100)

    if st.button("Save Habit"):
        add_habit(habit, progress)
        st.success("Habit Saved")
        st.rerun()

    habits = get_habits()

    if habits:

        df = pd.DataFrame(
            habits,
            columns=["ID", "Habit", "Progress"]
        )

        st.dataframe(df, use_container_width=True)

# ================= MOOD ANALYSIS =================

elif menu == "Mood Analysis":

    st.header("Mood Analysis")

    user_text = st.text_area("How are you feeling today?")

    if st.button("Analyze Mood"):

        result = save_mood(user_text)

        st.info(f"Detected Mood: {result}")

        if "Negative" in result:
            st.warning("You seem stressed today. Consider taking a short break.")

        elif "Positive" in result:
            st.success("Great! Keep up the positive energy.")

        else:
            st.info("Stay focused and productive.")
