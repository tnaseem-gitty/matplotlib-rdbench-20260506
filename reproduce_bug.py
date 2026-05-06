import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings('error')  # Convert warnings to errors

try:
    f, ax = plt.subplots()
    ax.xaxis.update_units(["a", "b"])
    ax.plot([], [])
    print("Plot created without errors.")
except Exception as e:
    print(f"Error occurred: {type(e).__name__}: {str(e)}")

try:
    ax.convert_xunits([])
    print("convert_xunits executed without errors.")
except Exception as e:
    print(f"Error in convert_xunits: {type(e).__name__}: {str(e)}")

print("Script completed.")
