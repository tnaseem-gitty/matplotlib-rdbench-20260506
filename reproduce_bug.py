from matplotlib import pyplot as plt
from matplotlib.widgets import SpanSelector
import time

fig, ax = plt.subplots()
ax.plot([10, 20], [10, 20])

print(f"X-axis limits before SpanSelector: {ax.get_xlim()}")

ss = SpanSelector(ax, print, "horizontal", interactive=True)

# Allow some time for the figure to update
plt.pause(0.1)

print(f"X-axis limits after SpanSelector: {ax.get_xlim()}")

plt.show()

print("Script completed successfully, no errors.")
