import pandas as pd
import numpy as np # We need this to create a "NaN" value

# --- 1. Installation & Import ---
# You'd run this in your terminal: pip install pandas
# The import is always:
# import pandas as pd

# --- 2. Create/Read Data (Instead of CSV, we'll make one) ---
# We'll create a "dirty" DataFrame with all the problems
# from your syllabus (missing data, duplicates, etc.)
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Bob', None, 'Eve'],
    'Age': [25, 27, 25, 30, 27, 40, 22],
    'Score': [9.5, 8.0, np.nan, 7.8, 8.0, 9.0, 8.8],
    'JoinDate': ['2023-01-10', '2023-01-11', '2023-01-10', '2023-01-12', '2023-01-11', '2023-01-13', '2023-01-14']
}
df = pd.DataFrame(data)

# If you WERE reading from a file, it would be:
# df = pd.read_csv('your_file.csv')

print("--- 1. Original 'Dirty' Data ---")
print(df)


# --- 3. Viewing the Data ---
print("\n--- 2. Viewing Data ---")
# See the first 3 rows
print("\nFirst 3 rows (df.head(3)):")
print(df.head(3))

# Get a quick summary of data types and non-null counts
print("\nData Info (df.info()):")
df.info()
# ^ This tells you 'Name' and 'Score' have missing data!


# --- 4. Cleaning Data (Part 1: Missing Values) ---
print("\n--- 3. Cleaning Missing Data ---")
# 'Name' has a 'None', 'Score' has a 'np.nan'.
# We can either DROP or FILL.

# Option A: Drop any row with a missing value
# clean_df = df.dropna()
# print(clean_df) # This would delete Charlie and the None-Name row

# Option B: Fill the missing values (much better)
# We'll fill the missing 'Score' with the average score
mean_score = df['Score'].mean()
df['Score'] = df['Score'].fillna(mean_score)

# We'll fill the missing 'Name' with a placeholder
df['Name'] = df['Name'].fillna('Unknown')

print("\nData after filling missing values:")
print(df)


# --- 5. Cleaning Data (Part 2: Removing Duplicates) ---
print("\n--- 4. Removing Duplicates ---")
# We still have two rows for 'Bob'
print(f"Size before: {len(df)}")
df = df.drop_duplicates()
print(f"Size after: {len(df)}")

print("\nData after dropping duplicates:")
print(df)


# --- 6. Pandas Time Series ---
print("\n--- 5. Time Series ---")
# Our 'JoinDate' column is just text ('object').
# We need to convert it to a real 'datetime' object.

# Step 1: Convert the column
df['JoinDate'] = pd.to_datetime(df['JoinDate'])

# Step 2: Set it as the DataFrame's index
# This makes the DataFrame "time-aware"
df = df.set_index('JoinDate')

print("\nData with Time Series Index:")
print(df)

# Now we can do cool time-based things,
# like get all data from a specific day:
print("\nData from 2023-01-10:")
print(df.loc['2023-01-10'])