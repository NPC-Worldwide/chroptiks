import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from chroptiks.plotting_utils import p3d

data_raw = {{ data_json | tojson }}
output_path = {{ output_path | tojson }}

data = json.loads(data_raw) if data_raw else {}

x = np.asarray(data.get("x", []), dtype=float)
y = np.asarray(data.get("y", []), dtype=float)
z = np.asarray(data.get("z", []), dtype=float)

output_path = os.path.abspath(output_path)
os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

# p3d.plot calls plt.show() which blocks in interactive mode; monkeypatch it off for this call.
original_show = plt.show
plt.show = lambda *args, **kwargs: None
try:
    out = p3d.plot(x, y, z)
finally:
    plt.show = original_show

out["fig"].savefig(output_path, dpi=250, bbox_inches="tight")

context["output"] = json.dumps({
    "path": output_path,
    "plot_type": "plot3d",
    "points": len(x),
})
