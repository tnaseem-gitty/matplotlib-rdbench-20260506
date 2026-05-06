import numpy as np
import matplotlib.pyplot as plt
from matplotlib.testing.decorators import image_comparison

@image_comparison(baseline_images=['hexbin_mincnt'], extensions=['png'])
def test_hexbin_mincnt():
    # Generate sample data
    np.random.seed(42)
    x, y = np.random.multivariate_normal([0, 0], [[1, 0.5], [0.5, 1]], size=1000).T
    z = np.ones_like(x)

    fig, axs = plt.subplots(2, 3, figsize=(15, 10))
    axs = axs.flatten()

    cases = [
        ("No mincnt, no C", {}),
        ("mincnt=1, no C", {"mincnt": 1}),
        ("No mincnt, C specified", {"C": z}),
        ("mincnt=1, C specified", {"C": z, "mincnt": 1}),
        ("mincnt=0, C specified", {"C": z, "mincnt": 0}),
    ]

    for ax, (title, kwargs) in zip(axs, cases):
        hb = ax.hexbin(x, y, gridsize=20, **kwargs)
        ax.set_title(title)
        ax.set_aspect('equal')
        
        # Count visible hexbins
        visible = np.sum(hb.get_array() > 0)
        ax.text(0.5, -0.1, f"Visible: {visible}", transform=ax.transAxes, ha='center')

    # Remove the unused subplot
    fig.delaxes(axs[-1])
    
    plt.tight_layout()

def test_hexbin_mincnt_counts():
    np.random.seed(42)
    x, y = np.random.multivariate_normal([0, 0], [[1, 0.5], [0.5, 1]], size=1000).T
    z = np.ones_like(x)

    cases = [
        ("No mincnt, no C", {}),
        ("mincnt=1, no C", {"mincnt": 1}),
        ("No mincnt, C specified", {"C": z}),
        ("mincnt=1, C specified", {"C": z, "mincnt": 1}),
        ("mincnt=0, C specified", {"C": z, "mincnt": 0}),
    ]

    results = []
    for title, kwargs in cases:
        hb = plt.hexbin(x, y, gridsize=20, **kwargs)
        visible = np.sum(hb.get_array() > 0)
        results.append(visible)
        plt.close()

    # Check that all cases have the same number of visible hexbins
    assert all(r == results[0] for r in results), "All cases should have the same number of visible hexbins"

    # Check that mincnt=1 cases have no hexbins with count < 1
    for title, kwargs in cases:
        if kwargs.get('mincnt', 0) == 1:
            hb = plt.hexbin(x, y, gridsize=20, **kwargs)
            assert np.all(hb.get_array()[hb.get_array() > 0] >= 1), f"Case '{title}' has hexbins with count < 1"
            plt.close()

