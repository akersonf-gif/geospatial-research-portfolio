"""Execute each notebook's code cells for a reproducibility smoke test."""
import json
import os
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
base=Path(__file__).resolve().parent
os.chdir(base)
notebooks=sorted(base.glob("*.ipynb"))
assert len(notebooks)==3
for notebook in notebooks:
    context={"__name__":"__main__"}
    for number,cell in enumerate(json.loads(notebook.read_text())["cells"],1):
        if cell["cell_type"]=="code":
            exec(compile("".join(cell["source"]),f"{notebook.name}:cell {number}","exec"),context)
            plt.close("all")
    print(f"PASS: {notebook.name}")
print("All three real-data notebooks passed.")
