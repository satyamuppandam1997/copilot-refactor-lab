def bubble_sort(items):
    """Sort a list in ascending order in place using bubble sort.

    Args:
        items: The list of comparable values to sort.

    Returns:
        The sorted list.
    """
    # This function has been refactored to track the final swap and reduce comparisons.
    end = len(items)

    while end > 1:
        new_end = 0

        for i in range(1, end):
            if items[i - 1] > items[i]:
                items[i - 1], items[i] = items[i], items[i - 1]
                new_end = i

        if new_end == 0:
            break

        end = new_end

    return items


def sum_of_squares(numbers):
    """Calculate the sum of the squares of the supplied numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    # This function has been simplified.
    return sum(n * n for n in numbers)

# Example usage
if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    sorted_arr = bubble_sort(arr)
    print("Sorted array is:", sorted_arr)

    numbers = [1, 2, 3, 4, 5]
    result = sum_of_squares(numbers)
    print("Sum of squares:", result)
