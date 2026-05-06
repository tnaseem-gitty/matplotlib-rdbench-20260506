import pytest
import matplotlib.pyplot as plt
from matplotlib.tests.test_pickle import test_pickle_draggable_legend

if __name__ == "__main__":
    try:
        test_pickle_draggable_legend()
        print("Test passed successfully!")
    except Exception as e:
        print(f"Test failed: {str(e)}")
    finally:
        plt.close('all')
