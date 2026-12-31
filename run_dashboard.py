import argparse
import importlib.util
import json
import os
from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parent
NOTEBOOK_PATH = PROJECT_DIR / "Rs-1.ipynb"
REQUIRED_MODULES = [
    "IPython",
    "pandas",
    "numpy",
    "matplotlib",
    "plotly",
    "sklearn",
    "xgboost",
    "shap",
    "gradio",
    "reportlab",
    "rdflib",
    "seaborn",
]


def load_cells():
    if not NOTEBOOK_PATH.exists():
        raise FileNotFoundError(f"Notebook not found: {NOTEBOOK_PATH}")

    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    cells = []
    for index, cell in enumerate(notebook.get("cells", []), start=1):
        if cell.get("cell_type") != "code":
            continue

        source = "".join(cell.get("source", []))
        lines = [
            line for line in source.splitlines()
            if not line.lstrip().startswith(("!pip install", "%pip install"))
        ]
        code = "\n".join(lines).strip()
        if code:
            cells.append((index, code))
    return cells


def check_dependencies():
    missing = [name for name in REQUIRED_MODULES if importlib.util.find_spec(name) is None]
    if missing:
        raise RuntimeError(
            "Missing Python packages: "
            + ", ".join(missing)
            + "\nInstall them in this Python environment with:\n"
            + "py -m pip install ipython notebook ipykernel pandas numpy matplotlib seaborn "
            + "scikit-learn xgboost shap gradio plotly reportlab rdflib"
        )


def main():
    parser = argparse.ArgumentParser(
        description="Run the notebook cells and open the Gradio dashboard."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate notebook code and dependencies without launching the dashboard",
    )
    args = parser.parse_args()

    check_dependencies()
    cells = load_cells()

    if args.check:
        for cell_number, code in cells:
            compile(code, f"{NOTEBOOK_PATH.name}:cell-{cell_number}", "exec")
        print(f"Notebook check passed: {len(cells)} executable cells; dependencies are installed.")
        return

    from IPython.core.interactiveshell import InteractiveShell

    os.chdir(PROJECT_DIR)
    shell = InteractiveShell.instance()
    shell.user_ns.update({
        "__name__": "__main__",
        "__file__": str(NOTEBOOK_PATH),
    })

    print(f"Running {NOTEBOOK_PATH.name} from top to bottom.")
    print("Notebook package-install cells are skipped; packages must already be installed.")
    for cell_number, code in cells:
        result = shell.run_cell(code, store_history=False)
        if result.error_before_exec is not None or result.error_in_exec is not None:
            raise SystemExit(
                f"Notebook cell {cell_number} failed. Fix the first error above, then rerun."
            )

    print("Notebook finished. If the dashboard did not start, check the last cell output.")


if __name__ == "__main__":
    main()
