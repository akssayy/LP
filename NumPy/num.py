import numpy as np

sales = np.array([
    [1000, 1500, 2000, 2500],
    [1200, 1800, 2200, 2800],
    [900, 1400, 1900, 2400]
])

print("Array")
print(sales)

print("Dimensions: ", sales.ndim)
print("Shape: ", sales.shape)
print("total elements: ", sales.size)
print("data type: ", sales.dtype)