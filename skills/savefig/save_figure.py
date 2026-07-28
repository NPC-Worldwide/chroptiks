import json
import os
import matplotlib.pyplot as plt

output_path = {{ output_path | tojson }}
dpi = {{ dpi | tojson }}
fmt = {{ format | tojson }}

try:
    dpi = int(dpi)
except Exception:
    dpi = 250

output_path = os.path.abspath(output_path)
os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
plt.savefig(output_path, dpi=dpi, format=fmt, bbox_inches="tight")

context["output"] = json.dumps({
    "path": output_path,
    "dpi": dpi,
    "format": fmt,
})
