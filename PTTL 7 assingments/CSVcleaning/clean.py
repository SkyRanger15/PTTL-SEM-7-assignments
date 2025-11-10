import pandas as pd
import numpy as np

# --- 1. Load the CSV file into a Pandas DataFrame ---
# A DataFrame is like a spreadsheet or a table in memory.
file_path = 'CSVcleaning\\dirty_data.csv'
df = pd.read_csv(file_path)

# --- 2. Remove Duplicate Rows ---
# The duplicated row for 'Bob' will be removed.
df.drop_duplicates(inplace=True)


# --- 3. Handle Missing Values ---
# We will fill the missing 'Salary' with the average salary,
# and the missing 'Age' with the median age.

# First, let's fix the 'Age' column which has a non-numeric value 'thirty'.
# pd.to_numeric with 'coerce' will turn invalid values (like 'thirty') into NaN (Not a Number).
df['Age'] = pd.to_numeric(df['Age'], errors='coerce')

# Now we can calculate the median age and fill the missing values.
median_age = df['Age'].median()
df['Age'].fillna(median_age, inplace=True)

# Calculate the average salary and fill the missing salary.
mean_salary = df['Salary'].mean()
df['Salary'].fillna(mean_salary, inplace=True)


# --- 4. Correct Data Types ---
# The 'Age' column might be a float because of the NaN, let's make it a whole number (integer).
df['Age'] = df['Age'].astype(int)

# The 'JoinDate' should be a proper date type, not just a string.
df['JoinDate'] = pd.to_datetime(df['JoinDate'])

print(df.info()) 

# The city 'pune' should be 'Pune'. We'll capitalize it.
df['City'] = df['City'].str.capitalize()

# The salary for Grace is negative, which is invalid. We'll make it positive.
# We use abs() to get the absolute value.
df['Salary'] = df['Salary'].abs()


df.to_csv('cleaned_data.csv', index=False)
print("\nCleaned data has been saved to 'cleaned_data.csv'")
