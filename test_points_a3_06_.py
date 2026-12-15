from a2_10_Build_Task_Tracker_v1 import delete_task

def test_total_points():
    points = [2, 3, 4]
    total = 10
    for point in points:
        total = total + point
    assert total == 19

def add_points(a, b):
    return a + b


def test_add_points():
    assert add_points(5, 3) == 8


def test_add_points_with_zero():
    assert add_points(10, 0) == 10


def test_add_points_with_negative():
    assert add_points(-5, 3) == -2


def test_delete_task():
    tasks = [
    {"title": "Learn Python", "done": False},
    {"title": "Learn Greek", "done": True},
    ]
    assert delete_task(tasks, 1) is True

def test_delete_task_invalid_number():
    tasks = [
    {"title": "Learn Python", "done": False},
    {"title": "Learn Greek", "done": True},
    ]
    assert delete_task(tasks, 10) is False
    assert len(tasks) == 2


def test_delete_task_none():
    tasks = [
    {"title": "Learn Python", "done": False},
    {"title": "Learn Greek", "done": True},
    ]
    assert delete_task(tasks, None) is False
    assert len(tasks) == 2


def test_delete_task_last():
    tasks = [
    {"title": "Learn Python", "done": False},
    {"title": "Learn Greek", "done": True},
    ]
    assert delete_task(tasks, 2) is True
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Learn Python"


def test_delete_task_empty():
    tasks = []
    assert delete_task(tasks, 1) is False
    assert len(tasks) == 0