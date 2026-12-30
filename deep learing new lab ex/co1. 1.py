
import numpy as np

# Vector Operations
v1 = np.array([1, 2, 3])
v2 = np.array([4, 5, 6])

print("Vector 1:", v1)
print("Vector 2:", v2)

print("Vector Addition:", v1 + v2)
print("Vector Subtraction:", v1 - v2)
print("Dot Product:", np.dot(v1, v2))

# Matrix Operations
m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])

print("\nMatrix 1:\n", m1)
print("Matrix 2:\n", m2)

print("Matrix Addition:\n", m1 + m2)
print("Matrix Subtraction:\n", m1 - m2)
print("Matrix Multiplication:\n", np.dot(m1, m2))
print("Transpose of Matrix 1:\n", m1.T)
print("Determinant of Matrix 1:", np.linalg.det(m1))
