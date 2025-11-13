# chroptiks

A comprehensive Python plotting toolkit that simplifies the creation of beautiful, publication-ready visualizations.

[![PyPI version](https://img.shields.io/pypi/v/chroptiks.svg)](https://pypi.org/project/chroptiks/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Description

chroptiks is a powerful Python package that offers advanced plotting utilities, making it easier to create complex and informative visualizations. Built on top of matplotlib, numpy, and scipy, it provides a clean, user-friendly interface for a wide variety of plotting needs with sensible defaults and extensive customization options.

## Features

chroptiks provides 13 different plot types out of the box:

- **hist1d** - 1D histograms with normalization and cumulative distributions
- **hist2d** - 2D histograms with density visualization and binning statistics
- **scat** - Scatter plots with color-coding and error bars
- **line** - Line plots with markers and styling
- **bar** - Bar charts with customization
- **box** - Box plots for distribution visualization
- **violin** - Violin plots for distribution comparison
- **heatmap** - Heatmaps with customizable colormaps
- **contour** - Contour plots (filled or line-based)
- **hexbin** - Hexagonal binning for large datasets
- **pie** - Pie charts with labels and percentages
- **polar** - Polar coordinate plots
- **p3d** - 3D scatter plots

## Installation

Install via pip:

```bash
pip install chroptiks
```

Or install from source:

```bash
git clone https://github.com/cagostino/chroptiks.git
cd chroptiks
python setup.py install
```

## Requirements

- Python 3.x
- matplotlib
- numpy
- scipy

## Quick Start

```python
import numpy as np
from chroptiks.plotting_utils import hist2d, hist1d, scat, line

# Generate sample data
x = np.linspace(-1, 1, 100000) + np.random.normal(0, 0.1, size=100000)
y = x**3 + np.random.normal(0, 0.3, size=100000)
z = np.random.normal(size=100000)

# Create a 2D histogram
hist2d.plot(x, y, nx=200, ny=200, xlabel='X', ylabel='Y')

# Create a 1D histogram
hist1d.plot(z, range=(-3, 3), bins=100, xlabel='Z', ylabel='Counts', normed=True)

# Create a scatter plot
scat.plot(x, y, ccode=z, color=None, edgecolor=None, vmin=-2, vmax=2)

# Create a line plot
t = np.linspace(0, 10, 1000)
line.plot(t, np.sin(t), color='blue', linewidth=2, xlabel='Time', ylabel='Amplitude')
```

## Detailed Examples

### 1D Histograms

```python
from chroptiks.plotting_utils import hist1d

# Basic histogram
hist1d.plot(data, bins=50, xlabel='Value', ylabel='Count')

# Normalized histogram
hist1d.plot(data, bins=50, normed=True, xlabel='Value', ylabel='Probability')

# Cumulative histogram
hist1d.plot(data, bins=50, cumulative=True, xlabel='Value', ylabel='Cumulative Count')
```

### 2D Histograms

```python
from chroptiks.plotting_utils import hist2d

# Basic 2D histogram
hist2d.plot(x, y, nx=100, ny=100)

# With color-coding by a third variable
hist2d.plot(x, y, nx=50, ny=50, ccode=z, ccodename='Z value', xlabel='X', ylabel='Y')

# With y-binning and percentiles
hist2d.plot(x, y, nx=200, ny=200, bin_y=True, size_y_bin=0.1,
            percentiles=True, xlabel='X', ylabel='Y')
```

### Scatter Plots

```python
from chroptiks.plotting_utils import scat

# Basic scatter
scat.plot(x, y, s=5, color='blue', alpha=0.5)

# Color-coded scatter (set color=None to use ccode)
scat.plot(x, y, ccode=z, color=None, edgecolor=None,
          vmin=-2, vmax=2, cmap='viridis', s=10)

# Scatter with binned statistics
scat.plot(x, y, bin_y=True, size_y_bin=0.2, percentiles=True,
          linecolor='red', xlabel='X', ylabel='Y')
```

### Line Plots

```python
from chroptiks.plotting_utils import line

# Basic line plot
line.plot(x, y, color='blue', linewidth=2)

# Line plot with markers
line.plot(x, y, color='red', linewidth=2, marker='o',
          markersize=3, linestyle='--')

# Multiple lines with legend
line.plot(x, y1, color='blue', label='Data 1', legend=True)
line.plot(x, y2, color='red', label='Data 2', legend=True)
```

### Box and Violin Plots

```python
from chroptiks.plotting_utils import box, violin

# Box plot for comparing distributions
data = [np.random.normal(0, std, 100) for std in range(1, 5)]
box.plot(data, labels=['Group 1', 'Group 2', 'Group 3', 'Group 4'],
         xlabel='Group', ylabel='Value', grid=True)

# Violin plot
violin.plot(data, labels=['Group 1', 'Group 2', 'Group 3', 'Group 4'],
            xlabel='Group', ylabel='Value', grid=True)
```

### Heatmaps

```python
from chroptiks.plotting_utils import heatmap

# Create a correlation matrix heatmap
data = np.random.rand(10, 10)
heatmap.plot(data, cmap='coolwarm', vmin=0, vmax=1,
             xlabel='Features', ylabel='Features',
             cbarlabel='Correlation', title='Correlation Matrix')
```

### Contour Plots

```python
from chroptiks.plotting_utils import contour

# Create mesh grid
x = np.linspace(-3, 3, 100)
y = np.linspace(-3, 3, 100)
X, Y = np.meshgrid(x, y)
Z = np.sqrt(X**2 + Y**2)

# Filled contour plot
contour.plot(X, Y, Z, levels=20, cmap='viridis', filled=True,
             xlabel='X', ylabel='Y', cbarlabel='Distance')

# Line contour plot
contour.plot(X, Y, Z, levels=10, filled=False, linewidths=2)
```

### Hexbin Plots

```python
from chroptiks.plotting_utils import hexbin

# For large datasets
x = np.random.randn(100000)
y = np.random.randn(100000)
hexbin.plot(x, y, gridsize=50, cmap='viridis',
            xlabel='X', ylabel='Y', cbarlabel='Count')
```

### Pie Charts

```python
from chroptiks.plotting_utils import pie

sizes = [30, 25, 20, 15, 10]
labels = ['Category A', 'Category B', 'Category C', 'Category D', 'Category E']
pie.plot(sizes, labels=labels, title='Distribution', autopct='%1.1f%%')
```

### Polar Plots

```python
from chroptiks.plotting_utils import polar

theta = np.linspace(0, 2*np.pi, 100)
r = np.abs(np.sin(2*theta))
polar.plot(theta, r, color='blue', linewidth=2, title='Polar Plot')
```

### 3D Plots

```python
from chroptiks.plotting_utils import p3d

x = np.random.randn(1000)
y = np.random.randn(1000)
z = np.random.randn(1000)
p3d.plot(x, y, z)
```

## Advanced Usage

### Figure and Axis Management

All plot functions accept `fig` and `ax` parameters for integration with existing figures:

```python
import matplotlib.pyplot as plt
from chroptiks.plotting_utils import line, scat

# Create a figure with subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Plot on specific axes
line.plot(x, y1, fig=fig, ax=ax1, makefigax=False, xlabel='X', ylabel='Y1')
scat.plot(x, y2, fig=fig, ax=ax2, makefigax=False, xlabel='X', ylabel='Y2')

plt.tight_layout()
plt.show()
```

### Saving Figures

```python
from chroptiks.plotting_utils import hist2d

# Create plot
hist2d.plot(x, y, nx=200, ny=200)

# Save with high DPI
hist2d.savefig('output.png', format='png', bbox_inches='tight')

# Close figure
hist2d.close()
```

## API Overview

All plot classes share a common interface:

- **plot(*args, **kwargs)**: Create the plot with the specified data and options
- **savefig(filename, format='png', bbox_inches='tight')**: Save the current figure
- **close()**: Close the current figure

Each plot type has specific parameters tailored to its visualization needs. See the docstrings for detailed parameter information.

## Design Philosophy

chroptiks is designed with these principles:

1. **Simplicity**: Simple tasks should be simple, complex tasks should be possible
2. **Consistency**: All plot types follow the same API patterns
3. **Flexibility**: Accept both simple and complex use cases
4. **Sensible Defaults**: Work out of the box with minimal configuration
5. **Matplotlib Compatible**: Seamlessly integrate with existing matplotlib workflows

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## License

This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.

## Author

Chris Agostino (cjp.agostino@gmail.com)

## Links

- Repository: https://github.com/cagostino/chroptiks
- PyPI: https://pypi.org/project/chroptiks/
- Issues: https://github.com/cagostino/chroptiks/issues

## Acknowledgments

Built with:
- [matplotlib](https://matplotlib.org/) - Comprehensive 2D plotting
- [numpy](https://numpy.org/) - Numerical computing
- [scipy](https://scipy.org/) - Scientific computing
