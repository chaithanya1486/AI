import numpy as np

matrix = []

print("Enter 9 numbers row by row:")

for i in range(3):
    row = list(map(int, input(f"Enter row {i + 1}: ").split()))
    matrix.append(row)

arr = np.array(matrix)

print("\nMatrix:")
print(arr)

print("Shape:", arr.shape)
print("Dimensions:", arr.ndim)
print("First row:", arr[0])
print("Second column:", arr[:, 1])