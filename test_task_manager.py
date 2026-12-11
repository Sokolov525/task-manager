import pytest
import task_manager as tm


@pytest.fixture
def tasks(tmp_path, monkeypatch):
    monkeypatch.setattr(tm, "FILE", tmp_path / "tasks.json")
    return []


def test_add_task(tasks):
    tm.add_task(tasks, "Study Python")
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Study Python"


def test_complete_task(tasks):
    tm.add_task(tasks, "Study Python")
    tm.complete_task(tasks, 1)
    assert tasks[0]["done"] is True


def test_delete_task(tasks):
    tm.add_task(tasks, "Study Python")
    tm.delete_task(tasks, 1)
    assert tasks == []


def test_search_task(tasks):
    tm.add_task(tasks, "Study Python")
    assert len(tm.search_tasks(tasks, "python")) == 1


def test_save_and_load(tasks):
    tm.add_task(tasks, "Read book")
    assert tm.load_tasks() == tasks


def test_invalid_id(tasks, capsys):
    tm.complete_task(tasks, 999)
    assert "Задача не найдена" in capsys.readouterr().out
    assert tasks == []
