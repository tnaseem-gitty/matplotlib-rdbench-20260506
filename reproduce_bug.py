import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)  # for reproducibility
data = np.random.rand(10)
print("Data:", data)

_, bins, _ = plt.hist(data, "auto", range=(0, 1), density=True)
print("Bins:", bins)

plt.close()  # close the plot to avoid displaying it

print("Script completed successfully, no errors.")
