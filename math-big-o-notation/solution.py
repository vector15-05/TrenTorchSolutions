def count_comparisons_linear_search(arr, target):
    """
    arr:    a list of numbers
    target: the value being searched for

    Returns:
        (found, comparisons): found is True if target is in arr, False
        otherwise. comparisons is the number of element-to-target
        comparisons actually performed (stop as soon as a match is
        found -- don't keep scanning).
    """
    # TODO: Implement a left-to-right linear scan, counting comparisons.
    comparisions = 0
    found = False

    for i in range(len(arr)):
        if(arr[i] == target):
            comparisions+= 1
            found = True
            return (found,comparisions)
        else:
            comparisions += 1
    return (found,comparisions)


def count_comparisons_binary_search(arr, target):
    """
    sorted_arr: a list of numbers, already sorted ascending
    target:     the value being searched for

    Returns:
        (found, comparisons): same shape as count_comparisons_linear_search,
        but using binary search -- each comparison must actually halve
        the remaining search space.
    """
    # TODO: Implement binary search from Theory, counting one
    # comparison per midpoint check.
    left = 0
    right = len(arr) - 1
    comparisions = 0
    while(left <= right):
        mid = (int)((left + right)/2)
        if(arr[mid] == target):
            comparisions += 1
            return (True,comparisions)
        elif(arr[mid]<target):
            left = mid + 1
            comparisions += 1
        else:
            right = mid-1
            comparisions += 1
    return (False,comparisions)
