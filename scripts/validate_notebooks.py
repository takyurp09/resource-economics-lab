"""Execute code cells in each notebook without requiring a Jupyter kernel."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
ROOT = Path(__file__).parents[1]


def main() -> None:
    failures = []
    for notebook in sorted((ROOT / "labs").glob("*.ipynb")):
        namespace = {"__name__": "__notebook__"}
        payload = json.loads(notebook.read_text())
        try:
            for cell in payload["cells"]:
                if cell["cell_type"] == "code" and "".join(cell["source"]).strip():
                    exec(compile("".join(cell["source"]), str(notebook), "exec"), namespace)
        except Exception as error:  # pragma: no cover - reports notebook context
            failures.append(f"{notebook.name}: {error}")
        finally:
            if "plt" in namespace:
                namespace["plt"].close("all")
    if failures:
        raise SystemExit("Notebook validation failed:\n" + "\n".join(failures))
    print(f"Executed {len(list((ROOT / 'labs').glob('*.ipynb')))} notebooks successfully.")


if __name__ == "__main__":
    main()
