import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")

from chroptiks.plotting_utils import scat

data_raw = {{ data_json | tojson }}
kwargs_raw = {{ kwargs_json | tojson }}
output_path = {{ output_path | tojson }}

data = json.loads(data_raw) if data_raw else {}
kwargs = json.loads(kwargs_raw) if kwargs_raw else {}

x = np.asarray(data.get("x", []), dtype=float)
y = np.asarray(data.get("y", []), dtype=float)

if "ccode" in data:
    kwargs["ccode"] = np.asarray(data["ccode"], dtype=float)
    kwargs.setdefault("color", None)
    kwargs.setdefault("edgecolor", None)

kwargs.setdefault("xlabel", kwargs.get("xlabel", "X"))
kwargs.setdefault("ylabel", kwargs.get("ylabel", "Y"))

output_path = os.path.abspath(output_path)
os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

out = scat.plot(x, y, **kwargs)
out["fig"].savefig(output_path, dpi=250, bbox_inches="tight")

result = {"path": output_path, "plot_type": "scatter"}
if "avg_y" in out:
    result["binned_trend"] = True
context["output"] = json.dumps(result)
