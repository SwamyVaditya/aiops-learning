"""
numpy_basics.py
Week 1 - NumPy Practice
"""

import numpy as np
import matplotlib.pyplot as plt

# TODO: Create arrays
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("Array:\n", arr)

# Basic operations
print("Shape:", arr.shape)
print("Sum:", arr.sum())
print("Mean:", arr.mean())
print("Transpose:\n", arr.T)

# TODO: Random numbers + histogram
random_data = np.random.randn(1000)
plt.hist(random_data, bins=30, color='blue', alpha=0.7)
plt.title("Random Data Histogram")
plt.show()
