import numpy as np
a = np.array([1, 2, 3])
b = np.array([10, 20, 30])

# --- Element-wise Math ---
print(f"\nAdd: {a + b}")         # [11 22 33]
print(f"Multiply: {a * b}")   # [10 40 90]

# --- Scalar Math (broadcasting) ---
print(f"\nAdd 5: {a + 5}")       # [6 7 8]
print(f"Multiply by 10: {a * 10}") # [10 20 30]

# --- Universal Functions (Ufuncs) ---
print(f"\nSquare root: {np.sqrt(a)}")
print(f"Sin: {np.sin(a)}")

# --- Aggregate Functions ---
data = np.array([1, 2, 3, 4, 5])
print(f"\nSum: {data.sum()}")
print(f"Mean: {data.mean()}")
print(f"Max: {data.max()}")

arr = np.array([5, 1, 10, 2, 8])

# --- Sorting ---
sorted_arr = np.sort(arr)
print(f"\nOriginal: {arr}")
print(f"Sorted: {sorted_arr}")

# --- Searching (np.where) ---
# Find the indices (positions) where a condition is true
indices = np.where(arr > 4)
print(f"Indices where arr > 4: {indices}") # (array([0, 2, 4]),)

# Use np.where like a ternary operator (if/else)
# (condition, if_true, if_false)
fixed_arr = np.where(arr > 4, "High", "Low")
print(f"High/Low: {fixed_arr}")