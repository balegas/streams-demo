def bubble_sort(arr):
    """Sort a list in ascending order using the bubble sort algorithm."""
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]
    print("Original:", data)
    sorted_data = bubble_sort(data)
    print("Sorted:  ", sorted_data)
