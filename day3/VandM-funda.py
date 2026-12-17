import numpy as np
a = np.array(list(map(int, input().split())))
b = np.array(list(map(int, input().split())))

n = int(input("Enter the number of elements:"))
matrix1 = []
for i in range(n):
    row = list(map(int, input(f"Enter the elements of row {i+1}: ").split()))
    matrix1.append(row)
matrix1 = np.array(matrix1)

matrix2 = []
for i in range(n):
    row = list(map(int, input(f"Enter the elements of row {i+1}: ").split()))
    matrix2.append(row)
matrix2 = np.array(matrix2)

print("Shape of the vector a:", a.shape)
print("Shape of the vector b:", b.shape)
print("Shape of the matrix1:", matrix1.shape)
print("Shape of the matrix2:", matrix2.shape)

print("Vector addition:",a+b)
print("Vector subtraction:",a-b)
print("Matrix addition:",matrix1 + matrix2)
print("Matrix subtraction:",matrix1 - matrix2)
print("Matrix multiplication:",matrix1 @ matrix2)
print("Element wise multiplication of matrix1 and matrix2 :",matrix1 * matrix2)
print("Dot product of vector a and vector b:",np.dot(a,b))
print("transpose of matrix1:",matrix1.T)
print("transpose of matrix2:",matrix2.T)


print("Normalization of the vector a:",np.linalg.norm(a,ord=2))
print("Normalization of the vector b:",np.linalg.norm(b,ord=2))

scalar = int(input("Enter scalar value: "))

print("Scalar multiplication of vector a:", scalar * a)
print("Scalar multiplication of vector b:", scalar * b)

print("Scalar multiplication of matrix1:", scalar * matrix1)
print("Scalar multiplication of matrix2:", scalar * matrix2)

print("determinant of matrix1:",abs(np.linalg.det(matrix1)))
print("Determinant of matrix2:",abs(np.linalg.det(matrix2)))

print("Inverse of matrix1:",np.linalg.inv(matrix1))
print("Inverse of matrix2:",np.linalg.inv(matrix2))

A = np.array([[2, 1], [1, 1]])
B = np.array([8, 5])

solution = np.linalg.solve(A, B)

print(solution)