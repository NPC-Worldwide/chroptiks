# chroptiks Examples

This directory contains comprehensive examples demonstrating all plot types available in chroptiks.

## Running the Gallery

To generate all example plots, run:

```bash
python gallery.py
```

This will create PNG files for each plot type in this directory.

## Example Files

After running the gallery script, you will find:

### 1D Histograms
- `hist1d_basic.png` - Basic histogram
- `hist1d_normalized.png` - Normalized histogram
- `hist1d_cumulative.png` - Cumulative histogram

### 2D Histograms
- `hist2d_basic.png` - Basic 2D histogram
- `hist2d_colorcode.png` - Color-coded by third variable
- `hist2d_binning.png` - With Y-binning and percentiles

### Scatter Plots
- `scatter_basic.png` - Basic scatter plot
- `scatter_colorcode.png` - Color-coded scatter
- `scatter_binned.png` - With binned statistics

### Line Plots
- `line_basic.png` - Basic line plot
- `line_markers.png` - Line plot with markers
- `line_multiple.png` - Multiple lines with legend

### Bar Charts
- `bar_basic.png` - Basic bar chart

### Box Plots
- `box_basic.png` - Box plot comparison

### Violin Plots
- `violin_basic.png` - Violin plot comparison

### Heatmaps
- `heatmap_basic.png` - Correlation heatmap
- `heatmap_random.png` - Random data heatmap

### Contour Plots
- `contour_filled.png` - Filled contour plot
- `contour_lines.png` - Line contour plot

### Hexbin Plots
- `hexbin_basic.png` - Basic hexbin plot
- `hexbin_correlated.png` - Correlated data hexbin

### Pie Charts
- `pie_basic.png` - Basic pie chart
- `pie_exploded.png` - Exploded pie chart

### Polar Plots
- `polar_basic.png` - Basic polar plot
- `polar_multiple.png` - Multiple polar curves

### Overview
- `overview_grid.png` - Grid showing multiple plot types

## Custom Examples

You can create your own examples by importing the plot objects:

```python
import numpy as np
from chroptiks.plotting_utils import hist2d, line, scatter

# Your data
x = np.random.randn(1000)
y = np.random.randn(1000)

# Create plot
hist2d.plot(x, y, nx=100, ny=100, xlabel='X', ylabel='Y')

# Save
hist2d.savefig('my_plot.png')
hist2d.close()
```

## Requirements

All examples require:
- numpy
- matplotlib
- scipy (for binning statistics)

These are automatically installed with chroptiks.
