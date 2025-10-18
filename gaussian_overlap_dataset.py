import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import multivariate_normal

# Ask user for population size
n = int(input("Enter the population size (n): "))

# Each group will have n/3 points
points_per_group = n // 3

print(f"\nGenerating dataset with {n} points ({points_per_group} per group)...")

# Set random seed for reproducibility
np.random.seed(42)

# Position the three Gaussians in a tight triangular arrangement
# to create significant overlap in the center
radius = 2.0  # Distance from origin to each mean

# Group means positioned in an equilateral triangle around origin
angle1, angle2, angle3 = 0, 2*np.pi/3, 4*np.pi/3
mean1 = np.array([radius * np.cos(angle1), radius * np.sin(angle1)])
mean2 = np.array([radius * np.cos(angle2), radius * np.sin(angle2)])
mean3 = np.array([radius * np.cos(angle3), radius * np.sin(angle3)])

# Shared covariance matrix (high variance to create overlap)
# Tuned so that approximately 1/3 of points fall in the overlap region
cov = np.array([[3.85, 0.0],
                [0.0, 3.85]])

# Generate points from each pure Gaussian distribution
group1_points = np.random.multivariate_normal(mean1, cov, points_per_group)
group2_points = np.random.multivariate_normal(mean2, cov, points_per_group)
group3_points = np.random.multivariate_normal(mean3, cov, points_per_group)

# Combine all points
all_points = np.vstack([group1_points, group2_points, group3_points])

# Calculate the probability density for each point under each distribution
dist1 = multivariate_normal(mean1, cov)
dist2 = multivariate_normal(mean2, cov)
dist3 = multivariate_normal(mean3, cov)

# Calculate densities for all points under each distribution
pdf1 = dist1.pdf(all_points)
pdf2 = dist2.pdf(all_points)
pdf3 = dist3.pdf(all_points)

# For a point to be in the TRIPLE overlap region, it must have reasonably high
# probability under ALL 3 distributions simultaneously.
# 
# Strategy: Use the MINIMUM probability across all 3 distributions for each point.
# Only points where this minimum is above a threshold are in the triple overlap.
# This ensures the point is not close to just 1 or 2 distributions, but to ALL 3.

# Stack the probabilities and find the minimum for each point
pdf_stack = np.column_stack([pdf1, pdf2, pdf3])
min_pdf = np.min(pdf_stack, axis=1)

# Calculate the probability at the geometric center (centroid of the three means)
# This is the "ideal" overlap point
center_point = (mean1 + mean2 + mean3) / 3
center_pdf1 = dist1.pdf(center_point)
center_pdf2 = dist2.pdf(center_point)
center_pdf3 = dist3.pdf(center_point)
center_min_pdf = min(center_pdf1, center_pdf2, center_pdf3)

# A point is in triple overlap if its minimum probability across all 3 distributions
# is at least a fraction of the center point's minimum probability
# Adjust this fraction to tune overlap size (lower = larger overlap region)
overlap_threshold_fraction = 0.20  # 20% of center's minimum probability

threshold = overlap_threshold_fraction * center_min_pdf

# Only points with high minimum probability across ALL distributions are in overlap
in_overlap = min_pdf > threshold
overlap_points = all_points[in_overlap]

# Calculate statistics for each group
def calculate_statistics(points, group_name, mean_true, cov_true):
    mean_sample = np.mean(points, axis=0)
    cov_sample = np.cov(points.T)
    std_sample = np.sqrt(np.diag(cov_sample))
    
    print(f"\n{group_name} Statistics:")
    print(f"  True Mean: [{mean_true[0]:.3f}, {mean_true[1]:.3f}]")
    print(f"  Sample Mean: [{mean_sample[0]:.3f}, {mean_sample[1]:.3f}]")
    print(f"  True Std Dev: [{np.sqrt(cov_true[0,0]):.3f}, {np.sqrt(cov_true[1,1]):.3f}]")
    print(f"  Sample Std Dev: [{std_sample[0]:.3f}, {std_sample[1]:.3f}]")
    print(f"  Sample Covariance Matrix:")
    print(f"    [[{cov_sample[0,0]:.3f}, {cov_sample[0,1]:.3f}]")
    print(f"     [{cov_sample[1,0]:.3f}, {cov_sample[1,1]:.3f}]]")
    print(f"  Number of points: {len(points)}")
    
    return mean_sample, std_sample, cov_sample

# Print statistics
print(f"\n{'='*60}")
print(f"PURE GAUSSIAN DISTRIBUTIONS GENERATED")
print(f"{'='*60}")

stats1 = calculate_statistics(group1_points, "Group 1 (Red)", mean1, cov)
stats2 = calculate_statistics(group2_points, "Group 2 (Blue)", mean2, cov)
stats3 = calculate_statistics(group3_points, "Group 3 (Green)", mean3, cov)

# Count overlap points per group
group1_in_overlap = in_overlap[:points_per_group].sum()
group2_in_overlap = in_overlap[points_per_group:2*points_per_group].sum()
group3_in_overlap = in_overlap[2*points_per_group:].sum()

print(f"\n{'='*60}")
print(f"OVERLAP REGION ANALYSIS:")
print(f"  Total points in overlap: {len(overlap_points)} ({100*len(overlap_points)/n:.1f}%)")
print(f"  Group 1 points in overlap: {group1_in_overlap} ({100*group1_in_overlap/points_per_group:.1f}%)")
print(f"  Group 2 points in overlap: {group2_in_overlap} ({100*group2_in_overlap/points_per_group:.1f}%)")
print(f"  Group 3 points in overlap: {group3_in_overlap} ({100*group3_in_overlap/points_per_group:.1f}%)")
print(f"\nOverlap region center: [{np.mean(overlap_points[:,0]):.3f}, {np.mean(overlap_points[:,1]):.3f}]")
print(f"{'='*60}")

# Create visualization
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))

# Left plot: All points colored by group
ax1.scatter(group1_points[:, 0], group1_points[:, 1], 
           c='red', alpha=0.5, s=40, label=f'Group 1 (n={points_per_group})', 
           edgecolors='darkred', linewidth=0.5)
ax1.scatter(group2_points[:, 0], group2_points[:, 1], 
           c='blue', alpha=0.5, s=40, label=f'Group 2 (n={points_per_group})', 
           edgecolors='darkblue', linewidth=0.5)
ax1.scatter(group3_points[:, 0], group3_points[:, 1], 
           c='green', alpha=0.5, s=40, label=f'Group 3 (n={points_per_group})', 
           edgecolors='darkgreen', linewidth=0.5)

# Mark the distribution means
ax1.scatter(*mean1, c='darkred', marker='X', s=400, edgecolors='black', 
           linewidth=2, label='Group 1 Mean', zorder=5)
ax1.scatter(*mean2, c='darkblue', marker='X', s=400, edgecolors='black', 
           linewidth=2, label='Group 2 Mean', zorder=5)
ax1.scatter(*mean3, c='darkgreen', marker='X', s=400, edgecolors='black', 
           linewidth=2, label='Group 3 Mean', zorder=5)

# Draw 2-sigma confidence ellipses for each distribution
from matplotlib.patches import Ellipse

def draw_confidence_ellipse(mean, cov, ax, n_std=2.0, **kwargs):
    eigenvalues, eigenvectors = np.linalg.eig(cov)
    angle = np.degrees(np.arctan2(eigenvectors[1, 0], eigenvectors[0, 0]))
    width, height = 2 * n_std * np.sqrt(eigenvalues)
    ellipse = Ellipse(mean, width, height, angle=angle, **kwargs)
    ax.add_patch(ellipse)

draw_confidence_ellipse(mean1, cov, ax1, n_std=2.0, 
                       edgecolor='darkred', facecolor='red', alpha=0.1,
                       linewidth=2, linestyle='--', label='2σ ellipse')
draw_confidence_ellipse(mean2, cov, ax1, n_std=2.0, 
                       edgecolor='darkblue', facecolor='blue', alpha=0.1,
                       linewidth=2, linestyle='--')
draw_confidence_ellipse(mean3, cov, ax1, n_std=2.0, 
                       edgecolor='darkgreen', facecolor='green', alpha=0.1,
                       linewidth=2, linestyle='--')

ax1.set_xlabel('X Coordinate', fontsize=12, fontweight='bold')
ax1.set_ylabel('Y Coordinate', fontsize=12, fontweight='bold')
ax1.set_title(f'Three Pure Gaussian Distributions (n={n})', 
             fontsize=14, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.legend(loc='best', fontsize=9)
ax1.axis('equal')

# Right plot: Highlighting overlap region
# Plot non-overlap points with transparency
non_overlap_mask = ~in_overlap
non_overlap_group1 = group1_points[non_overlap_mask[:points_per_group]]
non_overlap_group2 = group2_points[non_overlap_mask[points_per_group:2*points_per_group]]
non_overlap_group3 = group3_points[non_overlap_mask[2*points_per_group:]]

overlap_group1 = group1_points[in_overlap[:points_per_group]]
overlap_group2 = group2_points[in_overlap[points_per_group:2*points_per_group]]
overlap_group3 = group3_points[in_overlap[2*points_per_group:]]

ax2.scatter(non_overlap_group1[:, 0], non_overlap_group1[:, 1], 
           c='red', alpha=0.2, s=30, label=f'Group 1 Non-overlap')
ax2.scatter(non_overlap_group2[:, 0], non_overlap_group2[:, 1], 
           c='blue', alpha=0.2, s=30, label=f'Group 2 Non-overlap')
ax2.scatter(non_overlap_group3[:, 0], non_overlap_group3[:, 1], 
           c='green', alpha=0.2, s=30, label=f'Group 3 Non-overlap')

# Highlight overlap points
ax2.scatter(overlap_group1[:, 0], overlap_group1[:, 1], 
           c='red', alpha=0.8, s=60, edgecolors='black', linewidth=0.8,
           label=f'Group 1 Overlap (n={group1_in_overlap})')
ax2.scatter(overlap_group2[:, 0], overlap_group2[:, 1], 
           c='blue', alpha=0.8, s=60, edgecolors='black', linewidth=0.8,
           label=f'Group 2 Overlap (n={group2_in_overlap})')
ax2.scatter(overlap_group3[:, 0], overlap_group3[:, 1], 
           c='green', alpha=0.8, s=60, edgecolors='black', linewidth=0.8,
           label=f'Group 3 Overlap (n={group3_in_overlap})')

# Shade the overlap region
if len(overlap_points) > 0:
    from matplotlib.patches import Polygon
    from scipy.spatial import ConvexHull
    
    try:
        hull = ConvexHull(overlap_points)
        hull_points = overlap_points[hull.vertices]
        polygon = Polygon(hull_points, alpha=0.2, facecolor='yellow', 
                         edgecolor='orange', linewidth=3, label='Overlap Region')
        ax2.add_patch(polygon)
    except:
        pass  # Skip if hull cannot be computed

ax2.set_xlabel('X Coordinate', fontsize=12, fontweight='bold')
ax2.set_ylabel('Y Coordinate', fontsize=12, fontweight='bold')
ax2.set_title(f'Overlap Region Highlighted ({len(overlap_points)} pts, {100*len(overlap_points)/n:.1f}%)', 
             fontsize=14, fontweight='bold')
ax2.grid(True, alpha=0.3)
ax2.legend(loc='best', fontsize=8)
ax2.axis('equal')

# Add statistics text box
stats_text = (
    f'Dataset Statistics (n={n})\n'
    f'{"─"*42}\n'
    f'Each group: Pure Gaussian Distribution\n'
    f'{"─"*42}\n'
    f'Group 1: μ=[{mean1[0]:.2f}, {mean1[1]:.2f}]\n'
    f'         σ=[{np.sqrt(cov[0,0]):.2f}, {np.sqrt(cov[1,1]):.2f}]\n'
    f'Group 2: μ=[{mean2[0]:.2f}, {mean2[1]:.2f}]\n'
    f'         σ=[{np.sqrt(cov[0,0]):.2f}, {np.sqrt(cov[1,1]):.2f}]\n'
    f'Group 3: μ=[{mean3[0]:.2f}, {mean3[1]:.2f}]\n'
    f'         σ=[{np.sqrt(cov[0,0]):.2f}, {np.sqrt(cov[1,1]):.2f}]\n'
    f'{"─"*42}\n'
    f'Overlap: {len(overlap_points)} pts ({100*len(overlap_points)/n:.1f}%)'
)

ax1.text(0.02, 0.98, stats_text, transform=ax1.transAxes, 
        fontsize=9, verticalalignment='top', fontfamily='monospace',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.9))

plt.tight_layout()
plt.show()

print("\nVisualization complete!")
print("\nNote: Each group is a PURE Gaussian distribution.")
print("The overlap region is where all 3 distributions have significant probability density.")