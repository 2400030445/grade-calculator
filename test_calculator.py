from calculator import calculate_grade


def test_grade_a():
    assert calculate_grade(95) == "A"


def test_grade_b():
    assert calculate_grade(85) == "B"


def test_grade_f():
    assert calculate_grade(40) == "F"
    