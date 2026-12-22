
import pytest

from project import (
    add_task,
    view_tasks,
    delete_task,
    complete_task,
    calculate_progress,
    save_tasks,
    load_tasks
)


def sample_task():
    return {
        "id": 1,
        "title": "Complete Python assignment",
        "subject": "CS50P",
        "priority": "High",
        "deadline": "2026-11-25",
        "completed": False
    }


def test_add_task():
    tasks = []

    task = add_task(
        tasks,
        "Python assignment",
        "CS50P",
        "High",
        "2026-11-25"
    )

    assert len(tasks) == 1
    assert task["id"] == 1
    assert task["completed"] is False


def test_add_task_invalid():
    tasks = []

    with pytest.raises(ValueError):
        add_task(tasks, "", "CS50P", "High", "2026-11-25")

    with pytest.raises(ValueError):
        add_task(tasks, "Assignment", "CS50P", "Urgent", "2026-11-25")

    with pytest.raises(ValueError):
        add_task(tasks, "Assignment", "CS50P", "High", "invalid-date")


def test_view_tasks(capsys):
    tasks = [sample_task()]

    view_tasks(tasks)

    output = capsys.readouterr().out

    assert "Complete Python assignment" in output
    assert "CS50P" in output


def test_delete_task():
    tasks = [sample_task()]

    assert delete_task(tasks, 1) is True
    assert len(tasks) == 0
    assert delete_task(tasks, 99) is False


def test_complete_task():
    tasks = [sample_task()]

    assert complete_task(tasks, 1) is True
    assert tasks[0]["completed"] is True
    assert complete_task(tasks, 99) is False


def test_calculate_progress():
    assert calculate_progress([]) == 0

    tasks = [
        sample_task(),
        {**sample_task(), "id": 2, "completed": True},
        {**sample_task(), "id": 3, "completed": True},
        {**sample_task(), "id": 4}
    ]

    assert calculate_progress(tasks) == 50.0


def test_save_tasks(tmp_path):
    tasks = [sample_task()]
    file_path = tmp_path / "tasks.json"

    save_tasks(tasks, file_path)

    assert file_path.exists()


def test_load_tasks(tmp_path):
    file_path = tmp_path / "tasks.json"

    assert load_tasks(file_path) == []

    tasks = [sample_task()]
    save_tasks(tasks, file_path)

    assert load_tasks(file_path) == tasks


def test_save_and_load_tasks(tmp_path):
    tasks = [sample_task()]
    file_path = tmp_path / "saved_tasks.json"

    save_tasks(tasks, file_path)
    loaded_tasks = load_tasks(file_path)

    assert loaded_tasks == tasks


def test_load_missing_file(tmp_path):
    file_path = tmp_path / "missing.json"

    assert load_tasks(file_path) == []
