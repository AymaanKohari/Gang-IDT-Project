import numpy as np
import matplotlib.pyplot as plt

# 1. Setup Parameters
Q = 5  # Quality factor (matches the peak of 5 in your image)
r = np.linspace(0.01, 3.0, 500)  # Frequency ratio range (avoid 0 to prevent division error)

# 2. Define the Function
# Equation: A_norm = (1/r) / sqrt((1/r - r)^2 + (1/Q^2))
numerator = 1/r
denominator = np.sqrt((1/r - r)**2 + (1/Q)**2)
amplitude_normalized = numerator / denominator

# 3. Create the Plot
plt.figure(figsize=(8, 5))
plt.plot(r, amplitude_normalized, color='blue', linewidth=2)

# Formatting to match your image
plt.grid(True, which='both', linestyle='-', alpha=0.5)
plt.axhline(0, color='black', lw=1)
plt.axvline(0, color='black', lw=1)
plt.xlabel(r'Frequency Ratio ($r = \omega/\omega_0$)')
plt.ylabel(r'Normalized Amplitude ($A / (F_0/k)$)')
plt.title('Amplitude Response Curve')
plt.ylim(0, 5.5) # Matches the y-axis in your snippet
plt.xlim(0, 2.5)

plt.show()