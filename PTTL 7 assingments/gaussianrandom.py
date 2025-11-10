import numpy as np
import matplotlib.pyplot as plt

def generate_gaussian_numbers():
    mean = 0 
    sd = 0.5
    num_samples = 10000

    print(f"Generating {num_samples} random numbers with:")
    print(f"  - Mean : {mean}")
    print(f"  - Standard Deviation : {sd}")

    random_numbers = np.random.normal(loc=mean, scale=sd, size=num_samples)

    print("\nFirst 10 generated numbers:")
    print(random_numbers[:10])
        
    plt.hist(random_numbers, bins=50, density=True, alpha=0.7, color='skyblue', edgecolor='black')
    plt.title(f'Gaussian Distribution (mean={mean}, sd={sd})')
    plt.xlabel('Value')
    plt.ylabel('Frequency (Density)')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.axvline(mean, color='red', linestyle='dashed', linewidth=2, label=f'Mean = {mean}')
    plt.legend()
    
    plt.show()
    print("Plot displayed. Close the plot window to end the script.")

if __name__ == "__main__":
    generate_gaussian_numbers()
