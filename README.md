# Gaussian Overlap Dataset Generator

A Python script that generates synthetic datasets with three overlapping Gaussian distributions, visualizes them, and analyzes their overlap regions.

## Overview

This project creates 2D datasets where three Gaussian (normal) distributions are positioned in a triangular arrangement, creating a central region where all three distributions overlap significantly. This is useful for:

- Testing clustering algorithms
- Studying mixture models
- Understanding probability density functions
- Visualizing multi-modal distributions
- Educational demonstrations of statistical concepts

## Features

- **Pure Gaussian Distributions**: Each group is sampled from a true multivariate normal distribution
- **Controlled Overlap**: Approximately 30-35% of points fall in the triple-overlap region
- **Statistical Analysis**: Calculates and displays mean, standard deviation, and covariance for each group
- **Dual Visualizations**:
  - Left panel shows all three distributions with confidence ellipses
  - Right panel highlights the overlap region
- **Flexible Population Sizes**: Generate datasets of any size

## Requirements

```bash
pip install numpy matplotlib scipy
```

## Usage

### Interactive Mode

Run the main script and enter a population size when prompted:

```bash
python gaussian_overlap_dataset.py
```

You'll be asked to enter the population size (n), and the script will:
1. Generate n/3 points for each of the three groups
2. Calculate statistics for each group
3. Identify the overlap region
4. Display an interactive visualization

### Batch Mode

Use the helper script to generate multiple visualizations automatically:

```bash
# Generate default sizes (300, 900, 3000, 6000)
python run_gaussian_visualizations.py

# Generate custom sizes
python run_gaussian_visualizations.py 1000 5000 10000
```

All visualizations are saved to the `Images/` folder as PNG files.

## Dataset Structure

### Distribution Parameters

The three Gaussian distributions are positioned in an equilateral triangle:

- **Group 1 (Red)**:
  - Mean: [2.00, 0.00]
  - Covariance: [[3.85, 0.00], [0.00, 3.85]]

- **Group 2 (Blue)**:
  - Mean: [-1.00, 1.73]
  - Covariance: [[3.85, 0.00], [0.00, 3.85]]

- **Group 3 (Green)**:
  - Mean: [-1.00, -1.73]
  - Covariance: [[3.85, 0.00], [0.00, 3.85]]

### Overlap Detection

A point is considered in the triple-overlap region if its minimum probability density across all three distributions exceeds a threshold (20% of the center point's minimum probability). This ensures the point has significant probability under ALL three distributions simultaneously.

## Example Outputs

### Small Dataset (n=300)

![Gaussian Overlap n=300](Images/gaussian_overlap_n300.png)

**Results**: 100 points per group, 98 total in overlap (32.7%)

---

### Medium Dataset (n=900)

![Gaussian Overlap n=900](Images/gaussian_overlap_n900.png)

**Results**: 300 points per group, 313 total in overlap (34.8%)

---

### Large Dataset (n=3000)

![Gaussian Overlap n=3000](Images/gaussian_overlap_n3000.png)

**Results**: 1000 points per group, 956 total in overlap (31.9%)

---

### Very Large Dataset (n=6000)

![Gaussian Overlap n=6000](Images/gaussian_overlap_n6000.png)

**Results**: 2000 points per group, 2008 total in overlap (33.5%)

---

## Understanding the Visualizations

### Left Panel: Full Distribution View
- **Colored points**: Individual data points from each group
- **X marks**: True mean of each distribution
- **Dashed ellipses**: 2-sigma (95%) confidence regions
- **Color coding**: Red (Group 1), Blue (Group 2), Green (Group 3)

### Right Panel: Overlap Region Highlighted
- **Faded points**: Points outside the overlap region
- **Bold points**: Points within the triple-overlap region
- **Yellow polygon**: Convex hull of the overlap region
- **Black edges**: Emphasize overlap points

## Statistical Output

For each run, the script prints:

1. **Group Statistics**:
   - True vs. sample means
   - True vs. sample standard deviations
   - Sample covariance matrix
   - Number of points per group

2. **Overlap Analysis**:
   - Total points in overlap
   - Percentage of each group in overlap
   - Center coordinates of overlap region

Example output:
```
============================================================
PURE GAUSSIAN DISTRIBUTIONS GENERATED
============================================================

Group 1 (Red) Statistics:
  True Mean: [2.000, 0.000]
  Sample Mean: [2.022, 0.054]
  True Std Dev: [1.962, 1.962]
  Sample Std Dev: [1.933, 1.980]
  Number of points: 2000

============================================================
OVERLAP REGION ANALYSIS:
  Total points in overlap: 2008 (33.5%)
  Group 1 points in overlap: 648 (32.4%)
  Group 2 points in overlap: 656 (32.8%)
  Group 3 points in overlap: 704 (35.2%)
============================================================
```

## Files in This Repository

- **gaussian_overlap_dataset.py**: Main script for generating and visualizing data
- **run_gaussian_visualizations.py**: Helper script for batch generation
- **Images/**: Directory containing example visualization outputs
- **README.md**: This documentation file

## Applications

This dataset is ideal for:

- **Machine Learning**: Testing classification algorithms on ambiguous boundaries
- **Clustering**: Evaluating soft clustering methods (GMM, fuzzy c-means)
- **Statistics Education**: Demonstrating mixture models and multivariate distributions
- **Visualization**: Creating examples of overlapping probability distributions
- **Algorithm Development**: Benchmarking methods that handle uncertainty

## License

Feel free to use and modify this code for educational and research purposes.

## Author

Generated as part of a statistical computing assignment.
