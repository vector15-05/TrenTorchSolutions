import numpy as np


def classify_operation_result(arr: np.ndarray, operation_name: str) -> str:
    """
    Given a 1D array `arr` and one of the following operation
    names, perform that operation and return either "view" or
    "copy" based on whether the result shares memory with `arr`
    (use np.shares_memory to check, do not hardcode the answer):

      "basic_slice"     -> arr[1:4]
      "fancy_index"     -> arr[[0, 2]]
      "boolean_mask"    -> arr[arr > arr.mean()]
      "arithmetic"      -> arr + 1
      "explicit_array"  -> np.array(arr)

    Return exactly "view" or "copy" based on the actual observed
    result, not from memorized rules.
    """
    if(operation_name=="basic_slice"):
        arr1 = arr[1:4]
    elif(operation_name == "fancy_index"):
        arr1 = arr[[0,2]]
    elif(operation_name == "boolean_mask"):
        mask = arr > arr.mean()
        arr1 = arr[mask]
    elif(operation_name == "arithmetic"):
        arr1 = arr + 1
    else:
        arr1 = np.array(arr)
    return "copy" if not np.shares_memory(arr,arr1) else "view"
