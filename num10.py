import numpy as np

a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("Shape:", a.shape)
print("Size:", a.size)
print("Number of Dimensions:", a.ndim)
print("Datatype:", a.dtype)

b = a.astype(float)

print("\nArray after datatype conversion:")
print(b)

print("New Datatype:", b.dtype)