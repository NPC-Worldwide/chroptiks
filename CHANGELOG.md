# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.0] - 2025-11-13

### Added
- **8 New Plot Types**: Expanded from 5 to 13 plot types
  - `line` - Line plots with markers and styling options
  - `violin` - Violin plots for distribution visualization
  - `box` - Box plots with customizable colors
  - `heatmap` - Heatmaps with customizable colormaps
  - `contour` - Contour plots (filled and line-based)
  - `hexbin` - Hexagonal binning for large datasets
  - `pie` - Pie charts with labels and percentages
  - `polar` - Polar coordinate plots

### Enhanced
- **Comprehensive Documentation**
  - Complete rewrite of README.md with detailed examples for all plot types
  - Updated README.rst for PyPI with consistent formatting
  - Added Quick Start guide
  - Added API Overview section
  - Added Design Philosophy section
  - Added Advanced Usage examples with figure/axis management

- **Examples Gallery**
  - New `examples/` directory with comprehensive gallery script
  - `gallery.py` generates example plots for all 13 plot types
  - Includes overview grid showing all plot types
  - Examples README with usage instructions

- **Package Metadata**
  - Updated package description
  - Added comprehensive keywords for better discoverability
  - Added PyPI classifiers
  - Added Python version requirements (>=3.6)

### Improved
- Better consistency across all plot types
- Enhanced docstrings for all new functions
- More intuitive parameter names

## [0.1.7] - 2024

### Previous Releases
- Initial stable release with 5 plot types:
  - `hist1d` - 1D histograms
  - `hist2d` - 2D histograms with advanced binning
  - `scat` - Scatter plots with color-coding
  - `p3d` - 3D scatter plots
  - `bar` - Bar charts

[0.2.0]: https://github.com/cagostino/chroptiks/compare/v0.1.7...v0.2.0
[0.1.7]: https://github.com/cagostino/chroptiks/releases/tag/v0.1.7
