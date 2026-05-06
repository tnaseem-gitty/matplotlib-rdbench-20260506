import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
from matplotlib import pyplot
import numpy as np

np.random.seed(42)

X, Y = np.random.multivariate_normal([0.0, 0.0], [[1.0, 0.1], [0.1, 1.0]], size=1000).T
Z = np.ones_like(X)

def hexbin_info(hb):
    counts = hb.get_array()
    total = len(counts)
    visible = np.sum(counts > 0)
    min_count = np.min(counts[counts > 0]) if visible > 0 else 0
    return f"{visible} visible out of {total} total hexbins, min count: {min_count}, max count: {np.max(counts)}"


# Test cases

extent = [-5., 5., -5., 5.]
gridsize = (20, 20)

def count_visible_hexbins(ax):
    return len([p for p in ax.collections[0].get_paths() if p.vertices.size > 0])

test_cases = [
    ("No mincnt, no C", {}),
    ("mincnt=1, no C", {"mincnt": 1}),
    ("No mincnt, C specified", {"C": Z, "reduce_C_function": np.sum}),
    ("mincnt=1, C specified", {"C": Z, "reduce_C_function": np.sum, "mincnt": 1}),
    ("mincnt=0, C specified", {"C": Z, "reduce_C_function": np.sum, "mincnt": 0})
]

for case_name, kwargs in test_cases:
    fig, ax = pyplot.subplots(1, 1)
    hb = ax.hexbin(
        X, Y,
        extent=extent,
        gridsize=gridsize,
        linewidth=0.0,
        cmap='Blues',
        **kwargs
    )
    ax.set_facecolor("green")
    info = hexbin_info(hb)
    print(f"{case_name}: {info}")
    pyplot.close(fig)

print("Script completed successfully, no errors.")
