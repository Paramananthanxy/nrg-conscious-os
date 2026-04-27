"""
Task Planner
AI-powered daily task generation with carry-forwards and performance grading.
"""

import os
import json
import datetime
from ai_engine.gpt_client import get_ai_response
from ai_engine.prompt_builder import build_task_generation_prompt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TASKS_FILE = os.path.join(BASE_DIR, "tasks.json")


def _load_tasks():
    """Load all task data."""
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            pass
    return {}


def _save_tasks(data):
    """Save task data."""
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"⚠️ Task save error: {e}")


def _today():
    """Get today's date as ISO string."""
    return datetime.date.today().isoformat()


def _yesterday():
    """Get yesterday's date as ISO string."""
    return (datetime.date.today() - datetime.timedelta(days=1)).isoformat()


def get_todays_plan():
    """
    Get today's task plan.
    Auto-generates if none exists (includes carry-forwards from yesterday).
    """
    data = _load_tasks()
    today = _today()
    
    if today in data:
        return data[today]
    
    # Generate fresh plan
    plan = generate_daily_plan()
    data[today] = plan
    _save_tasks(data)
    
    return plan


def generate_daily_plan(user_goals=None):
    """
    AI-powered task plan generation.
    Includes missed tasks from yesterday as carry-forwards.
    """
    data = _load_tasks()
    yesterday = _yesterday()
    carry_forwards = []
    
    # Find missed tasks from yesterday
    if yesterday in data:
        yesterday_plan = data[yesterday]
        for task in yesterday_plan.get("tasks", []):
            if task.get("status") == "pending":
                carry_forwards.append(task["title"])
    
    # Build prompt
    prompt = build_task_generation_prompt(
        carry_forwards=carry_forwards,
        user_goals=user_goals
    )
    
    try:
        response = get_ai_response(prompt, temperature=0.7)
        
        # Try to parse JSON
        try:
            task_data = json.loads(response)
        except:
            # Fallback if response isn't valid JSON
            task_data = {
                "tasks": [
                    {"title": "Review priorities", "priority": "high", "estimated_duration": "30 mins"},
                    {"title": "Deep work session", "priority": "high", "estimated_duration": "2 hours"},
                    {"title": "Check emails", "priority": "medium", "estimated_duration": "30 mins"}
                ],
                "focus_area": "Productivity and focus"
            }
        
        # Add carry-forwards
        for carry in carry_forwards:
            task_data["tasks"].insert(0, {
                "title": f"[CARRY] {carry}",
                "priority": "high",
                "estimated_duration": "unknown",
                "status": "pending"
            })
        
        # Initialize all tasks with status
        for task in task_data.get("tasks", []):
            if "status" not in task:
                task["status"] = "pending"
        
        return task_data
        
    except Exception as e:
        print(f"⚠️ Task generation error: {e}")
        return {
            "tasks": [
                {"title": "Sample task 1", "priority": "high", "status": "pending"},
                {"title": "Sample task 2", "priority": "medium", "status": "pending"}
            ],
            "focus_area": "Productivity"
        }


def complete_task(task_index):
    """Mark a task as complete."""
    data = _load_tasks()
    today = _today()
    
    if today in data and task_index < len(data[today].get("tasks", [])):
        data[today]["tasks"][task_index]["status"] = "done"
        _save_tasks(data)
        return True
    
    return False


def mark_task_pending(task_index):
    """Mark a task as pending (not done)."""
    data = _load_tasks()
    today = _today()
    
    if today in data and task_index < len(data[today].get("tasks", [])):
        data[today]["tasks"][task_index]["status"] = "pending"
        _save_tasks(data)
        return True
    
    return False


def grade_day():
    """
    Grade today's performance (S/A/B/C/D tier).
    Based on task completion percentage.
    """
    data = _load_tasks()
    today = _today()
    
    if today not in data:
        return None
    
    tasks = data[today].get("tasks", [])
    if not tasks:
        return "N/A"
    
    completed = sum(1 for t in tasks if t.get("status") == "done")
    total = len(tasks)
    completion_rate = completed / total if total > 0 else 0
    
    # Grading scale
    if completion_rate >= 0.95:
        grade = "S"  # Perfect
    elif completion_rate >= 0.85:
        grade = "A"  # Excellent
    elif completion_rate >= 0.70:
        grade = "B"  # Good
    elif completion_rate >= 0.50:
        grade = "C"  # Acceptable
    else:
        grade = "D"  # Poor
    
    return {
        "grade": grade,
        "completion_rate": completion_rate,
        "completed": completed,
        "total": total
    }


def get_performance_history(days=7):
    """Get performance grades for last N days."""
    data = _load_tasks()
    history = []
    
    for i in range(days):
        date = (datetime.date.today() - datetime.timedelta(days=i)).isoformat()
        
        if date in data:
            grade = grade_day() if date == _today() else None
            if grade:
                history.append({
                    "date": date,
                    "grade": grade
                })
    
    return history


def get_all_tasks():
    """Get all tasks from all days."""
    return _load_tasks()


def reset_tasks():
    """Clear all task data."""
    _save_tasks({})
    print("🔄 Tasks reset.")
