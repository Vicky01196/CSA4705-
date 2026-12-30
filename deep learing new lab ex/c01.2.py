
import numpy as np

# Create a dataset
data = np.array([
    [2, 4, 6],
    [4, 8, 10],
    [6, 10, 14],
    [8, 12, 18]
])

# Calculate Covariance Matrix
cov_matrix = np.cov(data, rowvar=False)

print("Covariance Matrix:")
print(cov_matrix)

# Calculate Eigenvalues and Eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)

print("\nEigenvalues:")
print(eigenvalues)

print("\nEigenvectors:")
print(eigenvectors)

# Verify eigenvalue equation
print("\nVerification:")
print(np.allclose(
    cov_matrix @ eigenvectors,
    eigenvectors @ np.diag(eigenvalues)
))
