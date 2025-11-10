import matplotlib.pyplot as plt

# 1. Data
days = [1, 2, 3, 4, 5]
temperature = [20, 22, 21, 24, 23]

# 2. Plot
plt.plot(days, temperature, marker='o', linestyle='dotted')

# 3. Customize
plt.title("Weekly Temperature Trend")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.grid(True)

# 4. Show
plt.show()