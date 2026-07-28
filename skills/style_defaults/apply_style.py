import json
import os
import matplotlib as mpl
import matplotlib.pyplot as plt

from chroptiks.style import apply_chroptiks_style

apply_chroptiks_style()

report = {{ report | tojson }}
try:
    report = json.loads(report) if isinstance(report, str) else bool(report)
except Exception:
    report = False

summary = {"style_applied": True}
if report:
    summary["usetex"] = mpl.rcParams["text.usetex"]
    summary["font_family"] = list(mpl.rcParams["font.family"])
    summary["axes_labelsize"] = mpl.rcParams["axes.labelsize"]
    summary["image_cmap"] = mpl.rcParams["image.cmap"]
    summary["axes_prop_cycle"] = str(mpl.rcParams["axes.prop_cycle"])

context["output"] = json.dumps(summary)
