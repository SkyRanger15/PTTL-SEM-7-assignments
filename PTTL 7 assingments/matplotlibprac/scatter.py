import matplotlib.pyplot as plt

# 1. Data
study_hours = [2, 3, 5, 1, 4]
exam_score = [70, 75, 88, 65, 82]

# 2. Plot
plt.scatter(study_hours, exam_score, color='red', marker='o')

# 3. Customize
plt.title("Study Hours vs. Exam Score")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.grid(True)

# 4. Show
plt.show()