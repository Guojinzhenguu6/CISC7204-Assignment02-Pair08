"""Run the checked-in notebook's Python cells from the project root."""
import json
import os
from pathlib import Path

root = Path(__file__).resolve().parent
os.chdir(root)
notebook = root / "analysis.ipynb"
os.environ.setdefault("MPLBACKEND", "Agg")
namespace = {"__name__": "__main__"}
for number, cell in enumerate(json.loads(notebook.read_text(encoding="utf-8"))["cells"], 1):
    if cell["cell_type"] == "code":
        code = "".join(cell["source"])
        exec(compile(code, f"{notebook.name}:cell {number}", "exec"), namespace)
