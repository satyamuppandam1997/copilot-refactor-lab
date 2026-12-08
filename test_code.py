import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 3, 1, 2], [1, 2, 2, 3, 3]),
        ([5, -1, 0, -10, 2], [-10, -1, 0, 2, 5]),
    ],
)
def test_bubble_sort(items, expected):
    assert bubble_sort(items) == expected


def test_bubble_sort_sorts_in_place():
    items = [4, 2, 3, 1]

    result = bubble_sort(items)

    assert result is items
    assert items == [1, 2, 3, 4]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([1, -2, 3], 14),
        ([0, 0, 0], 0),
        ((n for n in range(4)), 14),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
