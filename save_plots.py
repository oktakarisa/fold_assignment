import matplotlib.pyplot as plt
import numpy as np
import os

# Ensure plots folder exists
os.makedirs("plots", exist_ok=True)

# Values (0–43 folds)
folds = list(range(44))
thickness = [0.00008 * (2**i) for i in folds]  # meters

# Plot 1: Thickness growth (linear scale)
plt.figure(figsize=(8,5))
plt.plot(folds, thickness, marker='o')
plt.title("Paper Thickness Growth (Linear Scale)")
plt.xlabel("Fold number")
plt.ylabel("Thickness (m)")
plt.grid(True)
plt.savefig("plots/thickness_linear.png")
plt.close()

# Plot 2: Thickness growth (log scale)
plt.figure(figsize=(8,5))
plt.semilogy(folds, thickness, marker='o')
plt.title("Paper Thickness Growth (Log Scale)")
plt.xlabel("Fold number")
plt.ylabel("Thickness (m, log scale)")
plt.grid(True, which="both")
plt.savefig("plots/thickness_log.png")
plt.close()

print("✅ Plots saved inside 'plots/' folder")
