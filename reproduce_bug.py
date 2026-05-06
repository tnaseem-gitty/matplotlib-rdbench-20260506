import numpy as np
import matplotlib.mlab as mlab

def flattop(N):
    n = np.arange(N)
    return 0.21557895 - 0.41663158 * np.cos(2 * np.pi * n / (N - 1)) + 0.277263158 * np.cos(4 * np.pi * n / (N - 1)) - 0.083578947 * np.cos(6 * np.pi * n / (N - 1)) + 0.006947368 * np.cos(8 * np.pi * n / (N - 1))

window = flattop(512)
x = np.random.randn(512)  # Create some random data

result, freqs, _ = mlab._spectral_helper(x=x, y=None, NFFT=512, Fs=1.0, detrend_func=mlab.detrend_none, window=window, noverlap=0, pad_to=None, sides='default', scale_by_freq=False, mode='psd')

print("window.sum():", window.sum())
print("np.abs(window).sum():", np.abs(window).sum())
print("window.sum()**2:", window.sum()**2)
print("np.abs(window).sum()**2:", np.abs(window).sum()**2)
print("np.abs(window).sum()**2 - window.sum()**2:", np.abs(window).sum()**2 - window.sum()**2)

# Correct normalization factor
normalization = np.sum(window**2)
print("Correct normalization factor (np.sum(window**2)):", normalization)

print("Final result shape:", result.shape)
print("Final result first few values:", result[:5])
print("Sum of result:", np.sum(result))
print("Script completed successfully, no errors.")
