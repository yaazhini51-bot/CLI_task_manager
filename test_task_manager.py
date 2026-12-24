import task_manager as tm


def test_add_task(monkeypatch, tmp_path):
    monkeypatch.setattr(
        tm, "TASKS_FILE", tmp_path / "tasks.json"
    )

    task = tm.add_task("Complete Python project", "2026-12-10")

    assert task["title"] == "Complete Python project"
    assert task["status"] == "pending"


def test_filter_by_status(monkeypatch, tmp_path):
    monkeypatch.setattr(
        tm, "TASKS_FILE", tmp_path / "tasks.json"
    )

    tm.add_task("Task One")
    tm.add_task("Task Two")
    tm.complete_task(1)

    tasks = tm.list_tasks(status="completed")

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Task One"


def test_filter_by_due_date(monkeypatch, tmp_path):
    monkeypatch.setattr(
        tm, "TASKS_FILE", tmp_path / "tasks.json"
    )

    tm.add_task("First task", "2026-12-05")
    tm.add_task("Second task", "2026-12-20")

    tasks = tm.list_tasks(due_before="2026-12-10")

    assert len(tasks) == 1
    assert tasks[0]["title"] == "First task"


def test_delete_task(monkeypatch, tmp_path):
    monkeypatch.setattr(
        tm, "TASKS_FILE", tmp_path / "tasks.json"
    )

    tm.add_task("Delete me")

    assert tm.delete_task(1) is True
    assert tm.list_tasks() == []