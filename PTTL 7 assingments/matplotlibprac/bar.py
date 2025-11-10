import matplotlib.pyplot as plt

# 1. Data
subjects = ['CS', 'English', 'Math']
marks = [99, 92, 95]

# 2. Plot
plt.bar(subjects, marks, color='skyblue')

# 3. Customize
plt.title("Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Marks Scored")

# 4. Show
plt.show()