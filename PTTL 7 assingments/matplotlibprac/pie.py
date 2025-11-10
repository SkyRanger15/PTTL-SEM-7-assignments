import matplotlib.pyplot as plt

# 1. Data
labels = ['Food', 'Rent', 'Transport', 'Savings']
sizes = [40, 30, 10, 20] # These are percentages
colors = ['gold', 'lightcoral', 'lightskyblue', 'lightgreen']
explode = (0.1, 0, 0, 0) # "explode" the 1st slice (Food)

# 2. Plot
plt.pie(sizes, labels=labels, colors=colors,
        autopct='%1.1f%%', shadow=True, startangle=140)

# 3. Customize
plt.title("Monthly Budget Breakdown")
plt.axis('equal')  # Ensures the pie is drawn as a circle.

# 4. Show
plt.show()