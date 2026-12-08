from main import bubble_sort, sum_of_squares


def test_bubble_sort_sorts_in_place_and_returns_list():
    values = [64, 34, 25, 12, 22, 11, 90]

    result = bubble_sort(values)

    assert values == [11, 12, 22, 25, 34, 64, 90]
    assert result is values


def test_bubble_sort_handles_empty_list():
    assert bubble_sort([]) == []


def test_bubble_sort_handles_already_sorted_list():
    values = [1, 2, 3, 4]

    assert bubble_sort(values) == [1, 2, 3, 4]


def test_bubble_sort_handles_duplicates():
    assert bubble_sort([3, 1, 2, 1]) == [1, 1, 2, 3]


def test_sum_of_squares_calculates_list():
    assert sum_of_squares([1, 2, 3, 4, 5]) == 55


def test_sum_of_squares_handles_empty_iterable():
    assert sum_of_squares([]) == 0


def test_sum_of_squares_accepts_generator():
    numbers = (number for number in range(4))

    assert sum_of_squares(numbers) == 14
