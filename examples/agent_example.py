"""
Agent example: use chroptiks programmatically and through the NPC team.

Run with:
    python examples/agent_example.py
"""

import json
import os

import matplotlib
import numpy as np

matplotlib.use("Agg")

# Direct plotting utilities -------------------------------------------------
from chroptiks.plotting_utils import hist1d, hist2d, scat

x = np.random.randn(5000)
y = x**3 + np.random.randn(5000) * 0.3
z = np.random.randn(5000)

os.makedirs("output", exist_ok=True)

out1 = hist1d.plot(z, range=(-4, 4), bins=60, xlabel="Z", ylabel="Counts")
out1["fig"].savefig("output/agent_hist1d.png", dpi=250, bbox_inches="tight")
print("Saved output/agent_hist1d.png")

out2 = hist2d.plot(x, y, nx=60, ny=60, xlabel="X", ylabel="Y")
out2["fig"].savefig("output/agent_hist2d.png", dpi=250, bbox_inches="tight")
print("Saved output/agent_hist2d.png")

out3 = scat.plot(x, z, ccode=y, color=None, edgecolor=None, xlabel="X", ylabel="Z")
out3["fig"].savefig("output/agent_scatter.png", dpi=250, bbox_inches="tight")
print("Saved output/agent_scatter.png")


# NPC team usage ------------------------------------------------------------
from npcpy.npc_compiler import Team

team = Team(team_path=os.path.join(os.path.dirname(__file__), "..", "chroptiks", "npc_team"))
npc = team.npcs["chroptiks"]

result = npc.jinxes_dict["quick_summary_plot"].execute(
    input_values={
        "data_json": json.dumps({"x": x[:200].tolist(), "y": y[:200].tolist()}),
        "plot_type": "auto",
        "kwargs_json": json.dumps({}),
        "output_path": os.path.abspath("output/agent_summary.png"),
    },
    npc=npc,
)
print("NPC result:", result["output"])
