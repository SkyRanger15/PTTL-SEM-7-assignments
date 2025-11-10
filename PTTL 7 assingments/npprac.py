import numpy as np

range_arr = np.arange(10, 20, 2) # (start, stop, step)
print(f"\nRange array: {range_arr}")

arr_2d = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
print(f"\n2D Array:\n{arr_2d}")
print(f"\nArray: \n{arr_2d}")
print(f"Shape: {arr_2d.shape}")     # (2, 3) -> 2 rows, 3 columns
print(f"DType: {arr_2d.dtype}")   # int64
print(f"Size: {arr_2d.size}")

arr = np.arange(1, 7) # [1 2 3 4 5 6]
print(f"\nOriginal: {arr}")

arr_reshaped = arr.reshape((3, 2)) # 2 rows, 3 cols
print(f"Reshaped:\n{arr_reshaped}")