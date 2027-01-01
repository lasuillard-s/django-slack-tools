from django_slack_tools.slack_messages.shortcuts import slack_message

from .models import Todo


def create_todo(title: str, description: str) -> Todo:
    """Create a new To Do."""
    todo = Todo.objects.create(title=title, description=description)
    slack_message("", template="TODO-CREATED", context={"title": todo.title})
    return todo


def mark_todo_as_completed(todo_id: int) -> None:
    """Mark a To Do as completed."""
    todo = Todo.objects.get(id=todo_id)
    todo.completed = True
    todo.save()
    slack_message("", template="TODO-COMPLETED", context={"title": todo.title})
