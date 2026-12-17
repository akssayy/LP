import numpy as np

students = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [90, 95, 100],
    [55, 65, 75]
])

print(students[0, :])
print(students[2, 1])
print(students[3, :]) 

print(students[0: 1,:])

print(students[:, 1])

numbers = np.array([10, 20, 30, 40, 50])

print(numbers[::-1])