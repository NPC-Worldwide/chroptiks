import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")

from chroptiks.plotting_utils import bar

data_raw = {{ data_json | tojson }}
kwargs_raw = {{ kwargs_json | tojson }}
output_path = {{ output_path | tojson }}

data = json.loads(data_raw) if data_raw else {}
kwargs = json.loads(kwargs_raw) if kwargs_raw else {}

x = np.asarray(data.get("x", []), dtype=float)
height = np.asarray(data.get("height", []), dtype=float)

kwargs.setdefault("xlabel", kwargs.get("xlabel", "X"))
kwargs.setdefault("ylabel", kwargs.get("ylabel", "Y"))

output_path = os.path.abspath(output_path)
os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

out = bar.plot(x, height, **kwargs)
out["fig"].savefig(output_path, dpi=250, bbox_inches="tight")

context["output"] = json.dumps({
    "path": output_path,
    "plot_type": "bar",
    "bars": len(x),
})
