'''
PW2 Lab A -- Motion from tracking data.

Read noisy free-fall position measurements, then:
  - differentiate once  -> velocity
  - differentiate twice -> acceleration
  - integrate acceleration back up -> recover velocity and position
'''

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import cumulative_trapezoid


# TODO 1: LOAD THE DATA

data = np.loadtxt("freefall.csv", delimiter=",", skiprows=1)

t = data[:, 0]  # Time (seconds)
y = data[:, 1]  # Vertical position (metres)

print("Number of measurements:", len(t))
print("Time range:", t[0], "to", t[-1], "seconds")


# TODO 2:  VELOCITY AND ACCELERATION

v = np.gradient(y, t)
a = np.gradient(v, t)

print("\n--- Differentiation results ---")
print("Mean acceleration:", np.mean(a), "m/s^2")
print("Acceleration standard deviation:", np.std(a), "m/s^2")


# TODO 3: INTEGRATE ACCELERATION TO RECOVER VELOCITY
#         AND POSITION

v_recovered = cumulative_trapezoid(a, t, initial=0) + v[0]

y_recovered = (
    cumulative_trapezoid(v_recovered, t, initial=0) + y[0]
)

max_difference = np.max(np.abs(y - y_recovered))

print("\n--- Integration results ---")
print("Maximum position difference:", max_difference, "m")


# TODO 4: CREATE THE THREE-PANEL FIGURE

fig, axes = plt.subplots(3, 1, figsize=(10, 12), sharex=True)

# Position
axes[0].plot(t, y, label="Original position")
axes[0].plot(t, y_recovered, "--", label="Recovered position")
axes[0].set_ylabel("Position (m)")
axes[0].set_title("Position vs Time")
axes[0].legend()
axes[0].grid(True)

# Velocity
axes[1].plot(t, v, label="Calculated velocity")
axes[1].set_ylabel("Velocity (m/s)")
axes[1].set_title("Velocity vs Time")
axes[1].legend()
axes[1].grid(True)

# Acceleration
axes[2].plot(t, a, label="Calculated acceleration")
axes[2].axhline(y=-9.81, color="red", linestyle="--",
                label="Theoretical acceleration (-9.81 m/s²)")
axes[2].set_xlabel("Time (s)")
axes[2].set_ylabel("Acceleration (m/s²)")
axes[2].set_title("Acceleration vs Time")
axes[2].legend()
axes[2].grid(True)

plt.tight_layout()

plt.savefig("motion.png", dpi=300)
plt.show()

print("\nGraph saved as motion.png")