import numpy as np
from typing import Any


def get_dtype_name(arr: np.ndarray) -> str:
    """
    Return the dtype of `arr` as a string (e.g. "int64").
    """
    return str(arr.dtype)


def create_with_dtype(values: list, dtype: Any) -> np.ndarray:
    """
    Create an ndarray from `values`, explicitly using the given
    `dtype`, and return it.
    """
    return np.array(values,dtype=dtype)


def convert_dtype(arr: np.ndarray, new_dtype: Any) -> np.ndarray:
    """
    Return a new array with the same values as `arr`, converted
    to `new_dtype`, without modifying the original array `arr`.
    """
    return arr.astype(new_dtype)
