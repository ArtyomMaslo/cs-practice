import numpy as np

# Задание 1. Создание векторов и матриц
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)

# Задание 2. Индексы и срезы в векторе
print("третий элемент:", hours[2])
print("последний элемент:", hours[-1])
print("индексы 2-5:", hours[2:6])
print("каждый второй:", hours[::2])
print("в обратном порядке:", hours[::-1])

# Задание 3. Строки и столбцы таблицы
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("форма:", temperatures.shape)
print("число измерений:", temperatures.ndim)
print("число элементов:", temperatures.size)
print("вторая строка, третий столбец:", temperatures[1, 2])
print("первая строка:", temperatures[0])
print("последний столбец:", temperatures[:, -1])
print("первые две строки без первого столбца:", temperatures[:2, 1:])
print("центральный фрагмент 2x2:", temperatures[0:2, 1:3])

# Задание 4. Прямоугольные срезы
matrix = np.arange(1, 26).reshape(5, 5)

print("первые три строки:", matrix[:3])
print("последние две строки:", matrix[-2:])
print("первые два столбца:", matrix[:, :2])
print("фрагмент строки 1-3, столбцы 2-4:", matrix[1:4, 2:5])
print("угловой блок 2x2:", matrix[-2:, -2:])

print("shape первых трёх строк:", matrix[:3].shape)
print("shape последних двух строк:", matrix[-2:].shape)
print("shape первых двух столбцов:", matrix[:, :2].shape)
print("shape фрагмента:", matrix[1:4, 2:5].shape)
print("shape углового блока:", matrix[-2:, -2:].shape)

# Задание 5. Изменение массива с помощью срезов
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1
# .copy() нужен, чтобы не изменить исходный массив hours при изменении changed_hours
print("changed_hours:", changed_hours)
print("исходный hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print("changed_matrix:")
print(changed_matrix)
print("исходная matrix:")
print(matrix)

# Задание 6. Изменение формы
numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("формы:", numbers.shape, table.shape, transposed.shape)
# reshape(3, 4) работает, потому что 12 элементов делятся на 3*4=12.
# reshape(5, 3) вызовет ошибку, потому что 12 не делится на 5*3=15.
# проверка ветки
