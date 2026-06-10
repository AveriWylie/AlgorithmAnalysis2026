def fn_ms(arr, left, right) -> [...]:

    if left < right:

        mid = (left + right) // 2
        fn_ms(arr, left, mid)
        fn_ms(arr, mid + 1, right)
        sArr = merge(arr, left, mid, right)

        return sArr


def merge(arr, left, mid, right) -> [...]:

    i = left
    j = mid + 1
    k = 0
    temp = [0] * (right - left +  1)

    while i <= mid and j <= right:

        if arr[i] <= arr[j]:
            temp[k] = arr[i]
            i += 1

        else:
            temp[k] = arr[j]
            j += 1

        k += 1

    while i <= mid:
        temp[k] = arr[i]
        i += 1
        k += 1

    while j <= right:
        temp[k] = arr[j]
        j += 1
        k += 1

    """
    Cannot just return temp,
    
    Because in the index-based design, arr is the only channel 
    of communication between the levels of the recursion.
    (IN_PLACE ARCHITECTURE)
    """
    for x in range(len(temp)):
        arr[left + x] = temp[x]

    return arr

"""
Local testing (uncomment to)
arr = [78, 16, 7, 9, 9, 1, 96, 114, 10, 11]
right = len(arr) - 1
left = 0
arr = fn_ms(arr, left, right)
print(arr)
"""