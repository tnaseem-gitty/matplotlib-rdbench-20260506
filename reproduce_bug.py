import matplotlib.pyplot as plt
import sys

def print_datalim(*ax):
    for i, ax_ in enumerate(ax):
        print(f"Axis {i+1} dataLim: {ax_.dataLim.intervaly}", end=' / ')
    print()

df1_index = ['16 May', '17 May']  # == df2_index
df1_values = [-22.717708333333402, 26.584999999999937]
df2_values = [-0.08501399999999998, -2.9833019999999966]

# Redirect stdout to a file
original_stdout = sys.stdout
with open('debug_output.txt', 'w') as f:
    sys.stdout = f

    print("Creating figure and first axis (ax1)")
    fig, ax1 = plt.subplots()
    print_datalim(ax1)

    print("\nPlotting stackplot on ax1")
    ax1.stackplot(df1_index, df1_values)
    print_datalim(ax1)

    print("\nCreating twin axis (ax2)")
    ax2 = ax1.twinx()  # instantiate a second axes that shares the same x-axis
    print_datalim(ax1, ax2)

    print("\nPlotting on ax2")
    ax2.plot(df1_index, df2_values)
    print_datalim(ax1, ax2)

    print("\nScript completed successfully, no errors.")

# Restore stdout
sys.stdout = original_stdout

print("Debug output has been written to debug_output.txt")
