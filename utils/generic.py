import numpy as np


def mean_array(arr):
    arr = np.array(arr, dtype=float)
    return float(np.mean(arr))

def min_max(arr):
    arr = np.array(arr, dtype=float)
    return {
        "min": float(np.min(arr)),
        "min_index": int(np.argmin(arr)),
        "max": float(np.max(arr)),
        "max_index": int(np.argmax(arr)),
    }


def get_column(df, column_name):
    if column_name not in df.columns:
        raise KeyError(f"Column '{column_name}' not found. Available columns: {list(df.columns)}")
    return df[column_name]




