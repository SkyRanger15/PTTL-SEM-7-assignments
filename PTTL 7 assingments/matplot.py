import matplotlib.pyplot as plt

# --- 1. Line Plot ---
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [150, 220, 180, 250, 230, 270]
plt.plot(months, sales, marker='o')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales ($)')
plt.show()

# --- 2. Bar Chart ---
houses = ['Gryffindor', 'Hufflepuff', 'Ravenclaw', 'Slytherin']
student_counts = [65, 55, 60, 62]
plt.bar(houses, student_counts)
plt.title('Student Distribution') 
plt.xlabel('House')
plt.ylabel('Number of Students')
plt.show()