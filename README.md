# CSPC - Computer Science for Physics and Chemistry
My coursework repository. Each practical is under PW1/Lab A/.

Setup.
Create the environment for a given lap:

conda env create -f PW1/Lab /environment.yml 
conda activate cspc

PW1 - Lab A: Reproducible Foundations

What I built:

Created a reproducible Conda environment with Python 3.11, NumPy, and pytest.
Implemented and tested a radioactive decay simulation.
Used Git for version control and GitHub for remote backup.
Added tests for invalid input and the analytical decay law.
Compared a pure-Python loop with a vectorised NumPy implementation.

Speed comparison (loop vs NumPy):

loop: 0.167497 s
NumPy: 0.000232 s
speed-up: 721.71 x

Tests: all passing (3/3)

Conclusion:

The NumPy implementation was much faster than the pure-Python loop in this benchmark.
The tests confirm that the simulation starts at N0, rejects negative decay rates, and agrees with the an

PW1 — Lab B

The observed data showed a decreasing count over time, which is consistent with radioactive decay. The observed data followed the same general decreasing trend as the analytical law (N(t)=N_0e^{-0.3t}). The Snakemake pipeline automatically generates figure.png from decay_observed.csv using plot.py.

## PW2 – Lab A: Motion from Tracking Data

### Objective
The aim of this practical work was to analyse free-fall motion using experimental position measurements. Numerical differentiation was used to estimate velocity and acceleration, while numerical integration was used to reconstruct the original motion.

### Method
- Loaded the time and position measurements from `freefall.csv`.
- Used `numpy.gradient()` to calculate velocity and acceleration.
- Calculated the mean and standard deviation of acceleration.
- Used `scipy.integrate.cumulative_trapezoid()` to reconstruct velocity and position.
- Compared the reconstructed position with the original measurements.
- Plotted position, velocity, and acceleration against time.

### Results
- Number of measurements: 80
- Time interval: 0.0–7.9 seconds
- Mean acceleration: −8.58 m/s²
- Acceleration standard deviation: 28.72 m/s²
- Maximum position difference after reconstruction: 0.785 m

### Discussion
The calculated mean acceleration is relatively close to the theoretical gravitational acceleration of −9.81 m/s². However, the large standard deviation indicates that numerical differentiation amplifies noise in the measured position data.

The reconstructed position differs from the original measurements because numerical differentiation and integration are affected by measurement noise and numerical errors.

### Output
The three-panel graph showing position, velocity, and acceleration is saved as `motion.png`.