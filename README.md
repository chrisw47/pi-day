# $\pi$ Day Repository

A collection of $\pi$-related projects and explorations, with a new addition each $\pi$ Day (March 14th).

## 2026: Monte Carlo Estimation of $\pi$

This year's contribution uses the **Monte Carlo method** to estimate $\pi$ by randomly sampling points in a square and determining what fraction fall within an inscribed circle.

### How It Works

The method relies on a simple geometric principle:
- Generate random points uniformly in the square $[-1, 1] \times [-1, 1]$
- Count how many fall within the unit circle (distance from origin $\leq 1$)
- The ratio of points inside the circle to total points approximates $\pi/4$
- Multiply by 4 to estimate $\pi$

As the number of samples increases, the estimate converges to the true value of $\pi$.

### Files

- **`exec.py`** - Main script that runs the Monte Carlo simulation and generates visualizations
  - Left subplot: scatter plot of 10,000 sampled points, colored by whether they fall inside (red) or outside (blue) the unit circle
  - Right subplot: log-log plot showing convergence of the $\pi$ estimate across different sample sizes (averaged over 30 trials)

- **`funcs.py`** - Core Monte Carlo function
  - `pi_montecarlo(samples)` - Generates random points and computes the fraction within the unit circle, returning both the coordinates and their distances from the origin

- **`pi day.tex`** - Comprehensive LaTeX document exploring the mathematical and scientific significance of $\pi$
  - Contains deeper explorations of fields where $\pi$ appears prominently (complex analysis, number theory, physics, etc.)
  - Complements the annual computational contributions with theoretical context

### Running the Code

Requires Python 3 with NumPy and Matplotlib.

```bash
conda activate learning-torch
python exec.py
```

The script will display an interactive plot and save a figure to `illustrations/montecarlo pi.png`.
