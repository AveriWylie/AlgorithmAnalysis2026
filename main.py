# Entries

# imports
from timer import estimate_complexity, print_complexity

from merge_sort import  fn_ms
from bin_search import  fn_bs

# ----------------------------------------------------------


def binSearch(n):
    arr = list(range(n))
    x = n // 2
    return (arr, 0, n - 1, x)

def mergeSort(n):
    arr = list(range(n))
    right = len(arr) - 1
    return (arr, 0, right)

byte = 1

if byte == 0:
    result = estimate_complexity(func=fn_bs, input_gen=binSearch, sizes=[100, 500, 1_000, 5_000, 10_000, 50_000, 100_000, 1_000_000, 10_000_000, 50_000_000, 100_000_000], trials=200)
    print_complexity(result, label="binary search  fn_bs(arr, left, right, x)")

elif byte == 1:
    result = estimate_complexity(func=fn_ms, input_gen=mergeSort, sizes=[100, 500, 1_000, 5_000, 10_000, 50_000, 75_000], trials=200)
    print_complexity(result, label="merge sort  fn_ms(arr, left, right)")
