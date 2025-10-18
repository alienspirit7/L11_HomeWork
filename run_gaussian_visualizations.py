#!/usr/bin/env python3
"""
Script to run gaussian_overlap_dataset.py with multiple population sizes
and save visualizations to the Images folder.

Usage:
    python run_gaussian_visualizations.py              # Uses default sizes
    python run_gaussian_visualizations.py 1000 5000    # Custom sizes
"""

import subprocess
import sys
import os

def run_gaussian_visualization(n):
    """Run gaussian_overlap_dataset.py with a specific population size."""
    print(f"\n{'='*70}")
    print(f"Running script with population size n={n}")
    print(f"{'='*70}\n")

    # Read the original script
    with open('gaussian_overlap_dataset.py', 'r') as f:
        script_content = f.read()

    # Modify the script to:
    # 1. Use n directly instead of input()
    # 2. Save the figure instead of showing it
    modified_script = script_content.replace(
        'n = int(input("Enter the population size (n): "))',
        f'n = {n}'
    )
    modified_script = modified_script.replace(
        'plt.show()',
        f'plt.savefig("Images/gaussian_overlap_n{n}.png", dpi=150, bbox_inches="tight")\n'
        f'print(f"\\nSaved plot to Images/gaussian_overlap_n{n}.png")'
    )

    # Write temporary script
    temp_filename = f'temp_gaussian_{n}.py'
    with open(temp_filename, 'w') as f:
        f.write(modified_script)

    # Run the script and capture output
    result = subprocess.run(
        [sys.executable, temp_filename],
        capture_output=True,
        text=True
    )

    # Print the output
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)

    # Clean up temporary script
    os.remove(temp_filename)

def main():
    # Create Images folder if it doesn't exist
    os.makedirs('Images', exist_ok=True)

    # Determine population sizes to use
    if len(sys.argv) > 1:
        # Use command-line arguments
        population_sizes = [int(arg) for arg in sys.argv[1:]]
    else:
        # Use default sizes
        population_sizes = [300, 900, 3000, 6000]

    # Run visualizations for each population size
    for n in population_sizes:
        run_gaussian_visualization(n)

    # Summary
    print(f"\n{'='*70}")
    print(f"All screenshots have been saved to the Images folder!")
    print(f"Generated {len(population_sizes)} visualization(s) with n = {population_sizes}")
    print(f"{'='*70}")

if __name__ == "__main__":
    main()
