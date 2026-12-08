# a basic bubble sort function
# This function has been refactored.
def bubble_sort(arr):
    """Sort a list in ascending order using the bubble sort algorithm.

    The list is modified in place and is also returned as the result.

    Args:
        arr: The list of comparable values to sort.

    Returns:
        The sorted list.
    """
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# This function has been simplified.
def sum_of_squares(numbers):
    """Calculate the sum of the squares of the supplied numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(n * n for n in numbers)

# Example usage
if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    sorted_arr = bubble_sort(arr)
    print("Sorted array is:", sorted_arr)

    numbers = [1, 2, 3, 4, 5]
    result = sum_of_squares(numbers)
    print("Sum of squares:", result)