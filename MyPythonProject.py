
# Simple Smart To-Do List Example

from datetime import date

# Define a Task
class Task:
    def __init__(self, title, importance, due=None):
        self.title = title
        self.importance = importance  # 1-5
        self.due = due  # due date (date object) or None

    def days_until_due(self):
        if self.due is None:
            return None
        return (self.due - date.today()).days

    def priority(self):
        # Simple formula: importance + urgency (10 - days left)
        days = self.days_until_due()
        urgency = 0
        if days is not None:
            urgency = max(0, 10 - days)  # closer the due date, higher the value
        return self.importance + urgency

# Create a list of tasks
tasks = [
    Task("Submit Project", 5, date(2025, 12, 3)),
    Task("Study Lecture", 4, date(2025, 12, 8)),
    Task("Buy Supplies", 2)
]

# Sort tasks by priority (highest first)
tasks_sorted = sorted(tasks, key=lambda t: t.priority(), reverse=True)

# Display tasks
for t in tasks_sorted:
    days = t.days_until_due()
    due_str = days if days is not None else "No due date"
    print(f"{t.title} | Importance: {t.importance} | Days left: {due_str} | Priority: {t.priority()}")
