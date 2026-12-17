
import numpy as np

# 1. Dataset: 5 students, 3 features
# Hours studied, hours slept, practice problems

X = np.array([
    [5, 7, 10],
    [6, 8, 15],
    [2, 6, 5],
    [8, 7, 20],
    [4, 5, 8]
])

# Actual marks
actual = np.array([70, 80, 45, 95, 55])

# 2. Weight vector
weights = np.array([5, 2, 1])

# Bias
bias = 10

# 3 & 4. Predictions using dot product + bias
predicted = np.dot(X, weights) + bias

print("Predicted Marks:", predicted)

# 5. Difference between actual and predicted
error = actual - predicted

print("Actual Marks:", actual)
print("Prediction Error:", error)

# 6. Mean Squared Error
mse = np.mean(error ** 2)

print("Mean Squared Error:", mse)

# 7. L2 norm of weights
norm = np.linalg.norm(weights)

print("L2 Norm:", norm)

# 8. Covariance matrix
cov_matrix = np.cov(X, rowvar=False)

print("\nCovariance Matrix:")
print(cov_matrix)

# Eigenvalues and eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)

print("\nEigenvalues:")
print(eigenvalues)

print("\nEigenvectors:")
print(eigenvectors)
