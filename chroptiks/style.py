"""
Style loader for chroptiks.

The repository ships a ``matplotlibrc`` in the package root so the same
publication-style defaults are used everywhere. Importing this module or
calling :func:`apply_chroptiks_style` applies that rc file to the current
matplotlib session.
"""

import os

import matplotlib as mpl
import matplotlib.pyplot as plt


def _find_matplotlibrc():
    """Return the absolute path to the bundled matplotlibrc."""
    here = os.path.dirname(os.path.abspath(__file__))
    # Prefer the copy inside the installed package.
    candidate = os.path.join(here, "matplotlibrc")
    if os.path.isfile(candidate):
        return candidate
    # Fallback for editable / source checkouts where the file sits at repo root.
    alt = os.path.join(os.path.dirname(here), "matplotlibrc")
    if os.path.isfile(alt):
        return alt
    raise FileNotFoundError(
        "Could not locate chroptiks matplotlibrc. "
        "Expected it inside or next to the chroptiks package."
    )


def apply_chroptiks_style():
    """Apply the bundled chroptiks matplotlib style."""
    rc_path = _find_matplotlibrc()
    mpl.rc_file(rc_path)


# Apply on import so all chroptiks plots share the style by default.
apply_chroptiks_style()
