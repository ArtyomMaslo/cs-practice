import numpy as np

def reshape_rows(values: list[float], width: int) -> list[list[float]]:
    if not values or width <= 0 or len(values) % width != 0:
        return []
    arr = np.array(values, dtype=float)
    return arr.reshape(-1, width).tolist()

def block(matrix: list[list[float]], rows: list[int], columns: list[int]) -> list[list[float]]:
    if not matrix or not rows or not columns:
        return []
    arr = np.array(matrix, dtype=float)
    return arr[np.ix_(rows, columns)].tolist()
