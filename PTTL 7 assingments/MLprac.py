import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns  # Built on Matplotlib, makes pretty plots
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

print("All libraries imported successfully!")

# --- STEP 1: LOAD DATA (PANDAS) ---
# We use Seaborn's inbuilt 'titanic' dataset for fast revision
print("\n--- STEP 1: LOADING DATA ---")
df = sns.load_dataset('titanic')


# --- STEP 2: EXPLORE & VISUALIZE (PANDAS & MATPLOTLIB/SEABORN) ---
# This is where we find the problems we need to clean.
print("\n--- STEP 2: EXPLORING DATA ---")
print("Data Info (Look for 'Non-Null' and 'Dtype'):")
df.info()
# ^ This info tells us:
#   1. 'age' and 'deck' have MANY missing values.
#   2. 'embarked' has a few missing values.
#   3. 'sex', 'embarked', 'who', 'embark_town' are 'object' (text)
#      and will need ENCODING.

# Let's make a plot (Assignment 2) to see who survived
plt.figure(1)
sns.countplot(data=df, x='sex', hue='survived')
plt.title('Survival Count by Sex')


# --- STEP 3: DATA CLEANING & ENCODING (PANDAS) ---
# This is the "Data Cleaning" part (Assignment 1)
print("\n--- STEP 3: CLEANING & ENCODING DATA ---")

# 1. Handle Missing Data (Cleaning)
# Fill missing 'age' with the average age
df['age'] = df['age'].fillna(df['age'].mean())

# Fill missing 'embarked' with the most common port (the 'mode')
df['embarked'] = df['embarked'].fillna(df['embarked'].mode()[0])

# 2. Drop columns we don't need (Cleaning)
# 'deck' is mostly empty, 'embark_town' is redundant, etc.
df = df.drop(['deck', 'embark_town', 'who', 'adult_male', 'alive'], axis=1)

# 3. Handle Categorical Data (Encoding)
# We must convert text ('sex', 'embarked') to numbers for the model.
# pd.get_dummies() is the fastest way. It does One-Hot Encoding.
df = pd.get_dummies(df, columns=['sex', 'embarked', 'class'], drop_first=True)

print("\nCleaned & Encoded Data (all numbers):")
df.info() # Check our work. All columns should be numeric and non-null!


# --- STEP 4: DEFINE FEATURES (X) and TARGET (y) ---
print("\n--- STEP 4: DEFINING X and y ---")
# 'y' is the one thing we want to predict: 'survived'
y = df['survived']

# 'X' is all the other data we use to make the prediction
# We drop 'survived' (the answer) and 'pclass' (it's now part of 'class_...')
# and 'passengerid' (it's just an ID)
X = df.drop(['survived', 'pclass'], axis=1)

print(f"X (Features) shape: {X.shape}")
print(f"y (Target) shape: {y.shape}")


# --- STEP 5: SPLIT DATA (SCIKIT-LEARN) ---
# This is the core 'train_test_split' from your syllabus
print("\n--- STEP 5: SPLITTING DATA ---")
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,     # 20% of data for testing
    random_state=42    # Ensures the split is the same every time
)

print(f"Training set size: {X_train.shape[0]} rows")
print(f"Testing set size: {X_test.shape[0]} rows")


# --- STEP 6: TRAIN THE MODEL (SCIKIT-LEARN) ---
print("\n--- STEP 6: TRAINING MODEL ---")
# We'll use a simple Logistic Regression, a good model for
# 'Yes/No' (binary) predictions like 'Survived/Died'.
model = LogisticRegression(max_iter=1000) # max_iter helps it solve

# This is the "training" step
model.fit(X_train, y_train)

print("Model has been trained!")


# --- STEP 7: EVALUATE THE MODEL (SCIKIT-LEARN & MATPLOTLIB) ---
print("\n--- STEP 7: EVALUATING MODEL ---")

# 1. Get Accuracy Score
# We use the 'test' data (X_test) that the model has NEVER seen
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy on Test Data: {accuracy * 100:.2f}%")

# 2. Get Confusion Matrix
# This shows us *what* the model got right and wrong.
cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

# 3. Plot the Confusion Matrix (Matplotlib/Seaborn)
plt.figure(2)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title('Confusion Matrix')
plt.xlabel('Predicted Label')
plt.ylabel('True Label')

print("\nShowing plots...")
plt.tight_layout() # Cleans up plot spacing
plt.show() # Show all plots we made (Countplot and Heatmap)

print("\n--- REVISION COMPLETE ---")