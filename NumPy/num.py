import numpy as np

students = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [90, 95, 100]
])

print("Array")
print(students)

print("Dimensions: ", students.ndim)
print("Shape: ", students.shape)
print("total elements: ", students.size)
print("data type: ", students.dtype)