"""
chroptiks Gallery - Comprehensive examples of all plot types

This script demonstrates all available plot types in chroptiks.
Run this script to see examples of each plot type.
"""

import numpy as np
import matplotlib.pyplot as plt
from chroptiks.plotting_utils import (
    hist1d, hist2d, scat, line, bar, box, violin,
    heatmap, contour, hexbin, pie, polar, p3d
)

# Set random seed for reproducibility
np.random.seed(42)

def example_hist1d():
    """1D Histogram Examples"""
    print("Creating 1D histogram examples...")

    # Generate data
    data = np.random.normal(0, 1, 10000)

    # Example 1: Basic histogram
    hist1d.plot(data, bins=50, xlabel='Value', ylabel='Count',
                title='Basic 1D Histogram')
    hist1d.savefig('examples/hist1d_basic.png')
    hist1d.close()

    # Example 2: Normalized histogram
    hist1d.plot(data, bins=50, normed=True,
                xlabel='Value', ylabel='Probability',
                title='Normalized 1D Histogram', c='blue')
    hist1d.savefig('examples/hist1d_normalized.png')
    hist1d.close()

    # Example 3: Cumulative histogram
    hist1d.plot(data, bins=50, cumulative=True,
                xlabel='Value', ylabel='Cumulative Count',
                title='Cumulative 1D Histogram', c='red')
    hist1d.savefig('examples/hist1d_cumulative.png')
    hist1d.close()

    print("  ✓ Saved hist1d examples")

def example_hist2d():
    """2D Histogram Examples"""
    print("Creating 2D histogram examples...")

    # Generate correlated data
    x = np.linspace(-1, 1, 10000) + np.random.normal(0, 0.1, 10000)
    y = x**3 + np.random.normal(0, 0.3, 10000)
    z = np.random.normal(size=10000)

    # Example 1: Basic 2D histogram
    hist2d.plot(x, y, nx=100, ny=100,
                xlabel='X', ylabel='Y',
                title='Basic 2D Histogram')
    hist2d.savefig('examples/hist2d_basic.png')
    hist2d.close()

    # Example 2: Color-coded by third variable
    hist2d.plot(x, y, nx=50, ny=50, ccode=z,
                ccodename='Z value',
                xlabel='X', ylabel='Y',
                title='2D Histogram with Color Coding')
    hist2d.savefig('examples/hist2d_colorcode.png')
    hist2d.close()

    # Example 3: With binning and percentiles
    hist2d.plot(x, y, nx=200, ny=200, bin_y=True,
                size_y_bin=0.1, percentiles=True,
                xlabel='X', ylabel='Y',
                title='2D Histogram with Y-binning')
    hist2d.savefig('examples/hist2d_binning.png')
    hist2d.close()

    print("  ✓ Saved hist2d examples")

def example_scatter():
    """Scatter Plot Examples"""
    print("Creating scatter plot examples...")

    # Generate data
    x = np.linspace(-2, 2, 1000)
    y = x**2 + np.random.normal(0, 0.5, 1000)
    z = np.sin(x) + np.random.normal(0, 0.1, 1000)

    # Example 1: Basic scatter
    scat.plot(x, y, s=10, color='blue', alpha=0.5,
              xlabel='X', ylabel='Y',
              title='Basic Scatter Plot')
    scat.savefig('examples/scatter_basic.png')
    scat.close()

    # Example 2: Color-coded scatter
    scat.plot(x, y, ccode=z, color=None, edgecolor=None,
              vmin=-1, vmax=1, cmap='viridis', s=15,
              xlabel='X', ylabel='Y',
              title='Color-Coded Scatter Plot')
    scat.savefig('examples/scatter_colorcode.png')
    scat.close()

    # Example 3: Scatter with binned statistics
    scat.plot(x, y, bin_y=True, size_y_bin=0.3,
              percentiles=True, linecolor='red',
              xlabel='X', ylabel='Y',
              title='Scatter with Binned Statistics')
    scat.savefig('examples/scatter_binned.png')
    scat.close()

    print("  ✓ Saved scatter examples")

def example_line():
    """Line Plot Examples"""
    print("Creating line plot examples...")

    # Generate data
    t = np.linspace(0, 10, 1000)
    y1 = np.sin(t)
    y2 = np.cos(t)
    y3 = np.sin(2*t) * np.exp(-t/10)

    # Example 1: Basic line plot
    line.plot(t, y1, color='blue', linewidth=2,
              xlabel='Time', ylabel='Amplitude',
              title='Basic Line Plot', grid=True)
    line.savefig('examples/line_basic.png')
    line.close()

    # Example 2: Line with markers
    x = np.linspace(0, 10, 20)
    y = np.sin(x)
    line.plot(x, y, color='red', linewidth=2,
              marker='o', markersize=6, linestyle='--',
              xlabel='X', ylabel='Y',
              title='Line Plot with Markers', grid=True)
    line.savefig('examples/line_markers.png')
    line.close()

    # Example 3: Multiple lines
    fig, ax = plt.subplots(figsize=(10, 6))
    line.plot(t, y1, color='blue', linewidth=2,
              label='sin(t)', fig=fig, ax=ax, makefigax=False)
    line.plot(t, y2, color='red', linewidth=2,
              label='cos(t)', fig=fig, ax=ax, makefigax=False)
    line.plot(t, y3, color='green', linewidth=2,
              label='damped sin(2t)', fig=fig, ax=ax, makefigax=False)
    ax.set_xlabel('Time')
    ax.set_ylabel('Amplitude')
    ax.set_title('Multiple Line Plot')
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.savefig('examples/line_multiple.png', dpi=250, bbox_inches='tight')
    plt.close()

    print("  ✓ Saved line examples")

def example_bar():
    """Bar Chart Examples"""
    print("Creating bar chart examples...")

    # Generate data
    categories = np.arange(1, 6)
    values = np.random.randint(10, 100, 5)

    bar.plot(categories, values, width=0.6, color='steelblue',
             xlabel='Category', ylabel='Value',
             title='Basic Bar Chart')
    bar.savefig('examples/bar_basic.png')
    bar.close()

    print("  ✓ Saved bar examples")

def example_box():
    """Box Plot Examples"""
    print("Creating box plot examples...")

    # Generate data with different distributions
    data = [np.random.normal(0, std, 100) for std in range(1, 5)]

    box.plot(data, labels=['Group 1', 'Group 2', 'Group 3', 'Group 4'],
             xlabel='Group', ylabel='Value',
             title='Box Plot Comparison', grid=True,
             boxcolor='lightblue', mediancolor='red')
    box.savefig('examples/box_basic.png')
    box.close()

    print("  ✓ Saved box plot examples")

def example_violin():
    """Violin Plot Examples"""
    print("Creating violin plot examples...")

    # Generate data with different distributions
    data = [np.random.normal(0, std, 200) for std in range(1, 5)]

    violin.plot(data, labels=['Group 1', 'Group 2', 'Group 3', 'Group 4'],
                xlabel='Group', ylabel='Value',
                title='Violin Plot Comparison', grid=True)
    violin.savefig('examples/violin_basic.png')
    violin.close()

    print("  ✓ Saved violin plot examples")

def example_heatmap():
    """Heatmap Examples"""
    print("Creating heatmap examples...")

    # Generate correlation matrix
    data = np.random.rand(10, 10)
    corr_matrix = np.corrcoef(data)

    heatmap.plot(corr_matrix, cmap='coolwarm', vmin=-1, vmax=1,
                 xlabel='Variable', ylabel='Variable',
                 cbarlabel='Correlation',
                 title='Correlation Heatmap')
    heatmap.savefig('examples/heatmap_basic.png')
    heatmap.close()

    # Random data heatmap
    random_data = np.random.rand(15, 20)
    heatmap.plot(random_data, cmap='viridis',
                 xlabel='X', ylabel='Y',
                 cbarlabel='Value',
                 title='Random Data Heatmap')
    heatmap.savefig('examples/heatmap_random.png')
    heatmap.close()

    print("  ✓ Saved heatmap examples")

def example_contour():
    """Contour Plot Examples"""
    print("Creating contour plot examples...")

    # Create mesh grid
    x = np.linspace(-3, 3, 100)
    y = np.linspace(-3, 3, 100)
    X, Y = np.meshgrid(x, y)
    Z = np.sqrt(X**2 + Y**2)

    # Example 1: Filled contour
    contour.plot(X, Y, Z, levels=20, cmap='viridis', filled=True,
                 xlabel='X', ylabel='Y', cbarlabel='Distance',
                 title='Filled Contour Plot')
    contour.savefig('examples/contour_filled.png')
    contour.close()

    # Example 2: Line contour
    Z2 = np.sin(X) * np.cos(Y)
    contour.plot(X, Y, Z2, levels=15, filled=False,
                 linewidths=2, cmap='plasma',
                 xlabel='X', ylabel='Y',
                 title='Line Contour Plot')
    contour.savefig('examples/contour_lines.png')
    contour.close()

    print("  ✓ Saved contour examples")

def example_hexbin():
    """Hexbin Plot Examples"""
    print("Creating hexbin plot examples...")

    # Generate large dataset
    x = np.random.randn(50000)
    y = np.random.randn(50000)

    hexbin.plot(x, y, gridsize=50, cmap='viridis',
                xlabel='X', ylabel='Y', cbarlabel='Count',
                title='Hexbin Plot for Large Dataset')
    hexbin.savefig('examples/hexbin_basic.png')
    hexbin.close()

    # Correlated data
    x2 = np.random.randn(50000)
    y2 = x2 + np.random.randn(50000) * 0.5
    hexbin.plot(x2, y2, gridsize=60, cmap='plasma',
                xlabel='X', ylabel='Y', cbarlabel='Count',
                title='Hexbin Plot - Correlated Data')
    hexbin.savefig('examples/hexbin_correlated.png')
    hexbin.close()

    print("  ✓ Saved hexbin examples")

def example_pie():
    """Pie Chart Examples"""
    print("Creating pie chart examples...")

    # Generate data
    sizes = [30, 25, 20, 15, 10]
    labels = ['Category A', 'Category B', 'Category C', 'Category D', 'Category E']

    pie.plot(sizes, labels=labels, title='Distribution Pie Chart',
             autopct='%1.1f%%', startangle=90)
    pie.savefig('examples/pie_basic.png')
    pie.close()

    # Exploded pie chart
    explode = (0.1, 0, 0, 0, 0)
    pie.plot(sizes, labels=labels, explode=explode,
             title='Exploded Pie Chart',
             autopct='%1.1f%%', shadow=True, startangle=45)
    pie.savefig('examples/pie_exploded.png')
    pie.close()

    print("  ✓ Saved pie chart examples")

def example_polar():
    """Polar Plot Examples"""
    print("Creating polar plot examples...")

    # Generate data
    theta = np.linspace(0, 2*np.pi, 100)
    r1 = np.abs(np.sin(2*theta))
    r2 = np.abs(np.cos(3*theta))

    # Example 1: Basic polar plot
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection='polar')
    polar.plot(theta, r1, color='blue', linewidth=2,
               title='Polar Plot - Rose Curve',
               fig=fig, ax=ax, makefigax=False)
    plt.savefig('examples/polar_basic.png', dpi=250, bbox_inches='tight')
    plt.close()

    # Example 2: Multiple polar curves
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection='polar')
    polar.plot(theta, r1, color='blue', linewidth=2,
               label='sin(2θ)', fig=fig, ax=ax, makefigax=False)
    polar.plot(theta, r2, color='red', linewidth=2,
               label='cos(3θ)', fig=fig, ax=ax, makefigax=False, legend=True)
    ax.set_title('Multiple Polar Curves')
    plt.savefig('examples/polar_multiple.png', dpi=250, bbox_inches='tight')
    plt.close()

    print("  ✓ Saved polar plot examples")

def example_3d():
    """3D Plot Examples"""
    print("Creating 3D plot examples...")

    # Generate 3D data
    n = 1000
    x = np.random.randn(n)
    y = np.random.randn(n)
    z = np.random.randn(n)

    # Note: 3D plots call plt.show() internally
    # p3d.plot(x, y, z)
    # For non-interactive saving, we skip this example

    print("  ✓ 3D plots require interactive mode")

def create_overview_grid():
    """Create an overview grid showing multiple plot types"""
    print("Creating overview grid...")

    fig = plt.figure(figsize=(16, 12))

    # Generate common data
    x = np.linspace(-2, 2, 1000)
    y = x**2 + np.random.normal(0, 0.3, 1000)
    z = np.random.normal(size=1000)

    # 1D Histogram
    ax1 = plt.subplot(3, 3, 1)
    ax1.hist(z, bins=50, color='steelblue', alpha=0.7)
    ax1.set_title('1D Histogram')
    ax1.set_xlabel('Value')
    ax1.set_ylabel('Count')
    ax1.grid(True, alpha=0.3)

    # 2D Histogram
    ax2 = plt.subplot(3, 3, 2)
    hist, xedges, yedges = np.histogram2d(x, y, bins=50)
    extent = [xedges[0], xedges[-1], yedges[0], yedges[-1]]
    ax2.imshow(hist.T**0.3, extent=extent, origin='lower',
               cmap='gray_r', aspect='auto')
    ax2.set_title('2D Histogram')
    ax2.set_xlabel('X')
    ax2.set_ylabel('Y')

    # Scatter
    ax3 = plt.subplot(3, 3, 3)
    scatter = ax3.scatter(x, y, c=z, cmap='viridis', s=5, alpha=0.6)
    ax3.set_title('Scatter Plot')
    ax3.set_xlabel('X')
    ax3.set_ylabel('Y')
    plt.colorbar(scatter, ax=ax3, label='Z')

    # Line Plot
    ax4 = plt.subplot(3, 3, 4)
    t = np.linspace(0, 10, 200)
    ax4.plot(t, np.sin(t), 'b-', linewidth=2, label='sin')
    ax4.plot(t, np.cos(t), 'r--', linewidth=2, label='cos')
    ax4.set_title('Line Plot')
    ax4.set_xlabel('Time')
    ax4.set_ylabel('Amplitude')
    ax4.legend()
    ax4.grid(True, alpha=0.3)

    # Box Plot
    ax5 = plt.subplot(3, 3, 5)
    data = [np.random.normal(0, std, 100) for std in range(1, 5)]
    bp = ax5.boxplot(data, labels=['A', 'B', 'C', 'D'], patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('lightblue')
    ax5.set_title('Box Plot')
    ax5.set_ylabel('Value')
    ax5.grid(True, alpha=0.3, axis='y')

    # Heatmap
    ax6 = plt.subplot(3, 3, 6)
    data_heat = np.random.rand(10, 10)
    im = ax6.imshow(data_heat, cmap='coolwarm', aspect='auto')
    ax6.set_title('Heatmap')
    plt.colorbar(im, ax=ax6)

    # Contour
    ax7 = plt.subplot(3, 3, 7)
    x_c = np.linspace(-3, 3, 50)
    y_c = np.linspace(-3, 3, 50)
    X, Y = np.meshgrid(x_c, y_c)
    Z = np.sqrt(X**2 + Y**2)
    cs = ax7.contourf(X, Y, Z, levels=15, cmap='viridis')
    ax7.set_title('Contour Plot')
    ax7.set_xlabel('X')
    ax7.set_ylabel('Y')
    plt.colorbar(cs, ax=ax7)

    # Hexbin
    ax8 = plt.subplot(3, 3, 8)
    x_hex = np.random.randn(5000)
    y_hex = np.random.randn(5000)
    hb = ax8.hexbin(x_hex, y_hex, gridsize=30, cmap='viridis')
    ax8.set_title('Hexbin Plot')
    ax8.set_xlabel('X')
    ax8.set_ylabel('Y')
    plt.colorbar(hb, ax=ax8)

    # Pie Chart
    ax9 = plt.subplot(3, 3, 9)
    sizes = [30, 25, 20, 15, 10]
    ax9.pie(sizes, labels=['A', 'B', 'C', 'D', 'E'],
            autopct='%1.1f%%', startangle=90)
    ax9.set_title('Pie Chart')
    ax9.axis('equal')

    plt.tight_layout()
    plt.savefig('examples/overview_grid.png', dpi=250, bbox_inches='tight')
    plt.close()

    print("  ✓ Saved overview grid")

if __name__ == '__main__':
    print("\n" + "="*60)
    print("chroptiks Gallery - Generating All Examples")
    print("="*60 + "\n")

    # Run all examples
    example_hist1d()
    example_hist2d()
    example_scatter()
    example_line()
    example_bar()
    example_box()
    example_violin()
    example_heatmap()
    example_contour()
    example_hexbin()
    example_pie()
    example_polar()
    example_3d()

    # Create overview
    create_overview_grid()

    print("\n" + "="*60)
    print("✓ All examples generated successfully!")
    print("Check the 'examples/' directory for output images")
    print("="*60 + "\n")
