import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")

from chroptiks.plotting_utils import hist1d

data_raw = {{ data_json | tojson }}
kwargs_raw = {{ kwargs_json | tojson }}
output_path = {{ output_path | tojson }}

data = np.asarray(json.loads(data_raw), dtype=float)
kwargs = json.loads(kwargs_raw) if kwargs_raw else {}

# Ensure defaults for agent-friendliness
kwargs.setdefault("xlabel", kwargs.get("xlabel", "Value"))
kwargs.setdefault("ylabel", kwargs.get("ylabel", "Counts"))

output_path = os.path.abspath(output_path)
os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

out = hist1d.plot(data, **kwargs)
out["fig"].savefig(output_path, dpi=250, bbox_inches="tight")

context["output"] = json.dumps({
    "path": output_path,
    "plot_type": "hist1d",
    "bins": len(out.get("bncenters", [])),
    "integral": float(out.get("int_", 0)),
})
