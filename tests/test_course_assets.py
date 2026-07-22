from pathlib import Path
import json


ROOT = Path(__file__).parents[1]


def test_twelve_module_lab_pairs_exist():
    modules = sorted((ROOT / "modules").glob("*.md"))
    labs = sorted((ROOT / "labs").glob("*.ipynb"))
    assert len(modules) == 12
    assert len(labs) == 12


def test_notebooks_are_valid_and_have_learning_sections():
    for path in (ROOT / "labs").glob("*.ipynb"):
        nb = json.loads(path.read_text())
        assert nb["nbformat"] == 4
        text = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "markdown")
        for heading in ["Learning objectives", "Economic question", "Policy experiment", "Takeaways"]:
            assert heading in text, f"{heading} missing from {path.name}"


def test_provenance_and_portal_present():
    assert (ROOT / "data/real/manifest.json").exists()
    assert (ROOT / "docs/provenance.md").exists()
    assert (ROOT / "portal/index.html").exists()

