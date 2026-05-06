import numpy as np
import matplotlib.pyplot as plt
from matplotlib.cbook import _safe_first_finite

# Test _safe_first_finite function
print(_safe_first_finite([np.nan, np.nan]))  # Should print nan

f, ax = plt.subplots()
ax.bar([np.nan], [np.nan])
ax.bar([np.nan], [0])
ax.bar([0], [np.nan])

print("Script completed successfully, no errors.")
