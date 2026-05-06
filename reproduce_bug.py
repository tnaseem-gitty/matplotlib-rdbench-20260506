import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1.inset_locator import inset_axes

try:
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=[5.5, 2.8])
    axins = inset_axes(ax, width=1.3, height=0.9)
    plt.show()
    print("Script completed successfully, no errors.")
except Exception as e:
    print(f"An error occurred: {str(e)}")
    import traceback
    traceback.print_exc()
