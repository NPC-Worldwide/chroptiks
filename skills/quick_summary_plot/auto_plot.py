import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")

from chroptiks.plotting_utils import hist1d, hist2d, scat

data_raw = {{ data_json | tojson }}
requested_type = {{ plot_type | tojson }}
kwargs_raw = {{ kwargs_json | tojson }}
output_path = {{ output_path | tojson }}

data = json.loads(data_raw) if data_raw else {}
kwargs = json.loads(kwargs_raw) if kwargs_raw else {}
output_path = os.path.abspath(output_path)
os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

keys = list(data.keys())
arrays = {k: np.asarray(v, dtype=float) for k, v in data.items()}

if requested_type == "auto":
    if len(keys) == 1:
        requested_type = "hist1d"
    elif len(keys) >= 2 and "ccode" in keys:
        requested_type = "hist2d"
    elif len(keys) >= 2:
        requested_type = "scatter"
    else:
        requested_type = "hist1d"

if requested_type == "hist1d":
    key = keys[0]
    kwargs.setdefault("xlabel", key)
    kwargs.setdefault("ylabel", "Counts")
    out = hist1d.plot(arrays[key], **kwargs)
elif requested_type == "hist2d":
    x = arrays.get("x", arrays.get(keys[0]))
    y = arrays.get("y", arrays.get(keys[1]))
    if "ccode" in arrays:
        kwargs["ccode"] = arrays["ccode"]
        kwargs.setdefault("color", None)
        kwargs.setdefault("edgecolor", None)
    kwargs.setdefault("xlabel", "X")
    kwargs.setdefault("ylabel", "Y")
    out = hist2d.plot(x, y, **kwargs)
else:
    x = arrays.get("x", arrays.get(keys[0]))
    y = arrays.get("y", arrays.get(keys[1]))
    if "ccode" in arrays:
        kwargs["ccode"] = arrays["ccode"]
        kwargs.setdefault("color", None)
        kwargs.setdefault("edgecolor", None)
    kwargs.setdefault("xlabel", "X")
    kwargs.setdefault("ylabel", "Y")
    out = scat.plot(x, y, **kwargs)

out["fig"].savefig(output_path, dpi=250, bbox_inches="tight")

context["output"] = json.dumps({
    "path": output_path,
    "plot_type": requested_type,
    "columns": keys,
})
