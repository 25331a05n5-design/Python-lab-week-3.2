
import numpy as np

# Create a 2D array
a = np.array([[1, 2, 3],
              [4, 5, 6]])
print("Original Array:")
print(a)
# Accessing elements
print("Element at (0,1):", a[0, 1])
# Display rows and columns
print("First Row:", a[0])
print("Second Column:", a[:, 1])
# Array Operations
print("Addition:")
print(a + 5)
print("Multiplication:")
print(a * 2)
# Transpose
print("Transpose:")
print(a.T)
