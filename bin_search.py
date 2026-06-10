def fn_bs(arr, left, right, x):

    if left > right:
        return None

    else:
        mid = (left + (right - left) // 2)

        if arr[mid] < x:
            return fn_bs(arr, (mid + 1), right, x)

        elif arr[mid] > x:
            return fn_bs(arr, left, (mid - 1), x)

        else:
            return mid
"""
local testing (uncomment)
arr = [1, 2, 6, 6, 9, 74, 96, 114, 1140]
right = len(arr) - 1
left = 0
x = 2
i = fn(arr, left, right, x)

print(f"index {i}, contained {x}")
"""
