
import numpy as np

# Step 1: Get 3x3 matrix from user
matrix = []

print("Enter 3x3 matrix elements:")

for i in range(3):
    row = list(map(int, input(f"Enter row {i+1}: ").split()))

    if len(row) != 3:
        print("Please enter exactly 3 numbers!")
        exit()

    matrix.append(row)

arr = np.array(matrix)

print("\nOriginal Matrix:")
print(arr)

# Step 2: Shape and dimensions
print("\nShape:", arr.shape)
print("Dimensions:", arr.ndim)

# Step 3: Row-wise and column-wise sums
print("\nRow-wise sum:", np.sum(arr, axis=1))
print("Column-wise sum:", np.sum(arr, axis=0))

# Step 4: Broadcasting - multiply every element by 2
print("\nMatrix multiplied by 2:")
print(arr * 2)

# Step 5: Boolean indexing
print("\nElements greater than 5:")
print(arr[arr > 5])

# Step 6: Reshape into 1D array
print("\n1D Array:")
print(arr.reshape(-1))
