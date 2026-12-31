# Embodied Semantic Reconfiguration for Explainable Smart Manufacturing

A Python notebook prototype for predictive maintenance and simulated production reconfiguration. It combines machine-failure prediction, machine-health reporting, feature-importance explanations, an OWL/RDF manufacturing ontology, TOPSIS-based alternative ranking, and a Gradio dashboard.

> **Prototype scope:** The notebook uses the AI4I 2020 dataset, not live factory sensors. Robot and conveyor actions are simulated; no physical equipment is controlled. Federated model training is not implemented in the current notebook.

## Project features

- Predicts machine failure probability with an XGBoost classifier.
- Reports machine health score, risk category, and maintenance priority.
- Shows feature-importance explanations to support operator review.
- Represents manufacturing entities and relationships with RDF/OWL using RDFLib.
- Evaluates simulated scenarios such as conveyor failure, torque overload, and demand surge.
- Filters and ranks feasible reconfiguration alternatives with TOPSIS using availability, quality, cost, lead time, efficiency, and energy criteria.
- Provides a minimal, tabbed Gradio interface for overview, machine health, what-if scenarios, fleet analytics, and safety information.
- Reports prototype metrics such as decision latency, simulated downtime, rerouting status, estimated OEE, and operator workload.

## Project files

```text
Rs-1/
├── Rs-1.ipynb                 # Main notebook and dashboard
├── run_dashboard.py           # Terminal launcher; opens the dashboard in a browser
├── README.md                  # This guide
├── system_architecture.svg    # System architecture diagram
├── use_case_diagram.svg       # UML use-case diagram
├── class_diagram.svg          # UML class diagram
└── ai4i2020.csv/
    └── ai4i2020.csv           # AI4I 2020 dataset
```

The notebook also writes `smart_manufacturing_ontology.owl.ttl` to the project folder when its ontology cell runs.

## Requirements

- Python 3.10 or later
- Visual Studio Code
- VS Code **Python** and **Jupyter** extensions
- The AI4I 2020 CSV dataset
- A modern web browser for the dashboard

The notebook is Python code and does not produce a compiled executable. “Compilation” for this project means preparing the Python environment and running the notebook cells.

## Run from VS Code on Windows

### 1. Open the project

In VS Code, choose **File → Open Folder** and open:

```text
C:\Users\anush\OneDrive\Desktop\Rs-1
```

Open `Rs-1.ipynb` from the Explorer. If prompted, install the Python and Jupyter extensions.

### 2. Install the Python packages

Open the VS Code terminal with **Ctrl+`** and run:

```powershell
py -m pip install ipykernel jupyter pandas numpy matplotlib seaborn scikit-learn xgboost shap gradio plotly reportlab rdflib
```

Wait for PowerShell to return to its prompt. A pip upgrade notice is optional and does not prevent running the notebook.

### 3. Select the notebook kernel

In the notebook’s upper-right corner, choose **Select Kernel** and select the Python interpreter where you installed the packages. If VS Code asks to install Jupyter support for that interpreter, accept.

### 4. Check the dataset path

The local notebook loader expects the dataset at:

```text
C:\Users\anush\OneDrive\Desktop\Rs-1\ai4i2020.csv\ai4i2020.csv
```

If you move the project, update the local dataset path in the notebook’s data-loading cell. The notebook also checks `/content/ai4i2020.csv` for Google Colab.

### 5. Run the notebook and open the dashboard

1. Choose **Run All** at the top of the notebook.
2. Let the cells execute from top to bottom. The first run may take several minutes for package installation and model training.
3. When the final cell starts Gradio, open the local URL printed in its output, usually `http://127.0.0.1:7860`.
4. Keep the notebook kernel running while using the dashboard.

To stop the dashboard, interrupt the final cell or shut down the notebook kernel.

## Run from the terminal and open the dashboard

After installing the requirements above, open PowerShell in the project folder and run:

```powershell
cd "C:\Users\anush\OneDrive\Desktop\Rs-1"
py run_dashboard.py
```

The launcher executes the notebook's code cells in order, skips its in-notebook package-install commands, and starts Gradio with automatic browser opening enabled. Set Google Chrome as your Windows default browser if you want the dashboard to open specifically in Chrome. Keep the terminal open while using the dashboard; press **Ctrl+C** there to stop it.

To check that packages are installed and notebook cells have valid Python syntax without starting the dashboard:

```powershell
py run_dashboard.py --check
```

## Dashboard workflow

1. **Overview:** Review fleet risk counts, average health, and model metrics.
2. **Machine Health:** Select a machine record and inspect its predicted failure risk, health, and feature importance.
3. **What-if Scenario:** Select a disturbance and demand level, then evaluate feasible alternatives and their TOPSIS ranking.
4. **Operator review:** Review the proposed simulated action and use the approval checkbox to record whether it is approved for simulation.
5. **Fleet Analytics / About and Safety:** Review fleet charts, ontology details, and prototype limitations.

The dashboard uses locally processed dataset records. The simulation panel does not send actuator commands to robots or conveyors.

## Troubleshooting

- **Dataset not found:** Confirm the CSV is named `ai4i2020.csv` and is in the expected folder shown above.
- **Module not found:** Install packages in the same Python environment selected as the notebook kernel, then restart the kernel and run all cells again.
- **Model not defined:** The dashboard cell now trains the XGBoost model if the preprocessed `df` is available. If it reports that `df` or required columns are missing, run the notebook cells from the beginning through preprocessing first.
- **Dashboard link does not appear:** Check that the final notebook cell completed successfully. If port 7860 is already in use, stop the other Gradio process and rerun the final cell.
- **A cell fails:** Read the full traceback in that cell’s output. Fix the earliest failing cell, then rerun the remaining cells in order.

## Important interpretation notes

- Health score and risk category are heuristic indicators created in the notebook; they are not independently validated clinical or engineering limits.
- Model performance metrics are based on the notebook’s train/test split of AI4I 2020 data and should not be treated as evidence of real-world factory performance.
- OEE, downtime, rerouting, and operator-workload values in the reconfiguration view are simulation estimates.
- The project is a laboratory decision-support prototype, not a certified industrial control or safety system.
- The research paper’s references should be checked against their publishers before academic submission; the list is not entirely composed of IEEE publications.

## PPT presentation guide

Presentation file: `C:\Users\anush\OneDrive\Desktop\Rp-review-sir-ppt-1.pptx`

Use the following short notes to present the slides:

1. **Title:** Introduce the project, your name, department, and guide.
2. **Agenda:** Briefly preview the abstract, motivation, related work, proposed approach, requirements, architecture, conclusion, and references.
3. **Abstract:** Summarize the predictive-maintenance dashboard, ontology-based scenario analysis, TOPSIS ranking, and safe action simulation.
4. **Introduction:** Explain how sensor data and XGBoost support machine-risk prediction, and how semantic context helps select responses to disruptions.
5. **Literature Survey:** Present the cited research themes: predictive maintenance, explainability, federated learning, and privacy. Do not describe every cited paper as an IEEE paper unless its publication venue is verified.
6. **Problem Statement:** Explain the challenges of unexpected failures, delayed maintenance, difficult-to-interpret predictions, and choosing a production response during disruptions.
7. **Proposed Research:** Describe disturbance scenarios, feasible alternatives, TOPSIS criteria, operator review, and simulation metrics.
8. **System Requirements:** Summarize the Python environment, libraries, AI4I CSV dataset, and browser needed to run the prototype.
9. **System Architecture:** Trace the flow from dataset and prediction through semantic analysis and TOPSIS to the dashboard, operator review, and evaluation.
10. **Conclusion:** Emphasize the prototype's integration of machine-risk analysis and simulated production decisions. State that live sensors, federated training, and physical actuation are not implemented.
11. **References:** Acknowledge the sources listed on the slide and verify their bibliographic details and publication venues before final submission.

### Optional live demonstration

Before the presentation, verify the dataset and Python dependencies, then run the dashboard from PowerShell:

```powershell
cd "C:\Users\anush\OneDrive\Desktop\Rs-1"
py run_dashboard.py
```

Show the **Overview**, select a record in **Machine Health**, and run one **What-if Scenario**. Keep the terminal open while the dashboard is in use. Explain that generated robot/conveyor actions and metrics are simulations, not commands or measured results from real equipment.
