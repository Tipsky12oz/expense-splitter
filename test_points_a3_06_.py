import pytest

from a2_10_Build_Task_Tracker_v1 import delete_task


def test_total_points():
    points = [2, 3, 4]
    total = 10
    for point in points:
        total = total + point
    assert total == 19

def add_points(a, b):
    return a + b

@pytest.mark.parametrize(
        "a, b, expected",
    [
        (5, 3, 8),
        (10, 0, 10),
        (-5, 3, -2),
    ],
)
def test_add_points(a, b, expected):
    assert add_points(a, b) == expected

@pytest.fixture
def sample_tasks():
    return [
        {"title": "Learn Python", "done": False},
        {"title": "Learn Greek", "done": True},
    ]


def test_delete_task(sample_tasks):
    assert delete_task(sample_tasks, 1) is True

def test_delete_task_invalid_number(sample_tasks):
    assert delete_task(sample_tasks, 10) is False
    assert len(sample_tasks) == 2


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