import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm
mean = 0
std_dev = 1
num_samples = 100000

gaussian_numbers = np.random.normal(loc = mean , scale=std_dev, size= num_samples)
print(gaussian_numbers[:10])

plt.hist(gaussian_numbers,bins=50,density=True, alpha = 0.7, color= 'skyblue', edgecolor= 'black')
plt.title(f'Gaussian Distribution (mean={mean}, sd={std_dev})')
plt.xlabel('Value')
plt.ylabel('Frequency (Density)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.axvline(mean, color='red', linestyle='dashed', linewidth=2, label=f'Mean = {mean}')
x_values = np.linspace(mean - 4*std_dev, 
                       mean + 4*std_dev, 
                       1000)

y_values = norm.pdf(x_values, loc=mean, scale=std_dev)
plt.plot(x_values, y_values, color='darkred', linewidth=2, label='Theoretical PDF')
plt.legend()


plt.show()


