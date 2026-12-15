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

tasks = [
    {"title": "Learn Python", "done": False},
    {"title": "Learn Greek", "done": True},
]


def delete_task(tasks: list[dict[str, str | bool]], number_delete: int | None) -> bool:
    if number_delete is None:
        return False
    index_delete = number_delete - 1
    if 0 <= index_delete < len(tasks):
        tasks.pop(index_delete)
        return True
    else:
        print("Такой задачи нет")
        return False

def test_delete_task():
    tasks = [
    {"title": "Learn Python", "done": False},
    {"title": "Learn Greek", "done": True},
    ]
    assert delete_task(tasks, 1) is True