from ai_engine import productivity_suggestion
from modules.task_manager import get_tasks

def get_ai_recommendation():
    tasks = get_tasks()
    return productivity_suggestion(len(tasks))
