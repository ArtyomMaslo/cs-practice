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

def column_means(matrix: list[list[float]]) -> list[float]:
    if not matrix:
        return []
    arr = np.array(matrix, dtype=float)
    if arr.ndim < 2 or arr.shape[1] == 0:
        return []
    means = arr.mean(axis=0)
    return np.round(means, 6).tolist()

def column_range(matrix: list[list[float]], column: int) -> float:
    if not matrix:
        return 0.0
    arr = np.array(matrix, dtype=float)
    if arr.ndim < 2 or column < 0 or column >= arr.shape[1]:
        return 0.0
    col = arr[:, column]
    return float(np.round(col.max() - col.min(), 6))
