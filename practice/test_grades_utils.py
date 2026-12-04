"""Happy-path and regression tests for the Lab 08 grade utilities."""

from grades_utils import add_grade, average, letter, top_n


def test_average_happy():
    assert average([8, 9, 10]) == 9.0


def test_top_n_happy():
    assert top_n({"An": 9, "Binh": 7, "Chi": 8}, 3)[0] == "An"


def test_add_grade_happy():
    assert add_grade("An", 8.0, {}) == {"An": [8.0]}


def test_letter():
    assert [letter(x) for x in (9, 7.5, 6, 4.5, 2)] == ["A", "B", "C", "D", "F"]


# ---- regression tests (one per bug report) ----------------------------------
def test_bug1_average_empty():
    assert average([]) == 0.0


def test_bug2_top_n_returns_n():
    scores = {"An": 9, "Binh": 7, "Chi": 8, "Dung": 8}
    assert top_n(scores, 3) == ["An", "Chi", "Dung"]
    assert top_n(scores, 1) == ["An"]
    assert top_n(scores, 0) == []
    assert top_n({"Dung": 9, "An": 9, "Binh": 8}, 3) == ["An", "Dung", "Binh"]


def test_bug3_add_grade_new_book_each_time():
    book_a = add_grade("An", 8.0)
    book_b = add_grade("Binh", 6.0)
    assert book_a == {"An": [8.0]}
    assert book_b == {"Binh": [6.0]}
    assert book_a is not book_b
