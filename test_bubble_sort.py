import pytest
from bubble_sort import bubble_sort


def test_sorted():
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]

def test_reverse():
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]

def test_unsorted():
    assert bubble_sort([64, 34, 25, 12, 22, 11, 90]) == [11, 12, 22, 25, 34, 64, 90]

def test_duplicates():
    assert bubble_sort([3, 1, 2, 1]) == [1, 1, 2, 3]

def test_single():
    assert bubble_sort([42]) == [42]

def test_empty():
    assert bubble_sort([]) == []
