# AI Inference Energy Efficiency Dashboard

A professional Streamlit dashboard for estimating and visualizing AI inference energy, carbon emissions, electricity cost, latency, and optimization impact.

This project is designed as a transparent scenario-analysis tool for understanding how AI inference workloads interact with hardware, utilization, data center overhead, regional carbon intensity, and optimization strategies.

---

## Results Preview

The dashboard compares hardware, workload, region, facility PUE, and optimization scenarios.

### Dashboard Overview
![Dashboard Main](outputs/figures/dashboard_main.png)

### Scenario Comparison
![Comparison](outputs/figures/dashboard_comparison.png)

### Optimization Analysis
![Optimization](outputs/figures/dashboard_optimization.png)

### Sensitivity Analysis
![Sensitivity](outputs/figures/dashboard_sensitivity.png)

---

## Why This Project Matters

AI systems do not only consume energy during training. Inference at scale can become a major operational load, especially when models serve millions of requests per month.

This project demonstrates how to estimate and compare inference-side energy using:

- hardware power assumptions
- workload intensity
- utilization
- data center PUE
- regional grid carbon intensity
- optimization methods such as batching, quantization, pruning, and caching

---

## Key Features

- Interactive Streamlit dashboard
- Scenario-based inference energy model
- Hardware comparison
- Workload comparison
- PUE and carbon sensitivity analysis
- Optimization simulator
- Carbon and electricity cost estimates
- Generated plots and reports
- Methodology and assumptions documentation
- Tests for core model logic

---

## Data Credibility

This project uses two layers of data.

### Public reference layer

Public sources are used for hardware power, data center PUE, and electricity carbon factors where available.

Examples:

- NVIDIA T4 maximum power: 70 W
- NVIDIA A100 PCIe 80GB TDP: 300 W
- NVIDIA H100 PCIe TDP: 350 W
- NVIDIA H100 SXM configurable TDP up to 700 W
- Uptime Institute 2024 average PUE: 1.56
- Ember global electricity carbon intensity: 480 gCO₂/kWh
- Germany electricity carbon intensity: 371 gCO₂/kWh

### Scenario modelling layer

The following values are synthetic and adjustable:

- inference throughput
- workload compute intensity
- latency
- optimization multipliers
- cache hit rate
- electricity price

This project is not a provider-specific measurement system. It is a transparent scenario simulator and methodology demonstration.

---

## Project Structure

```text
ai-inference-energy-dashboard/
├── app/
│   └── app.py
├── data/
│   ├── hardware_specs.csv
│   ├── infrastructure_profiles.csv
│   ├── optimization_scenarios.csv
│   ├── region_energy_factors.csv
│   └── workload_scenarios.csv
├── docs/
│   ├── assumptions.md
│   ├── methodology.md
│   └── references.md
├── outputs/
│   ├── figures/
│   └── reports/
├── src/
│   ├── data_loader.py
│   ├── energy_model.py
│   └── generate_outputs.py
├── tests/
│   └── test_energy_model.py
├── requirements.txt
└── README.md
```

---

## How to Run

### 1. Create virtual environment

```bash
python -m venv .venv
```

### 2. Activate environment

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate static outputs

```bash
python src/generate_outputs.py
```

### 5. Launch dashboard

```bash
streamlit run app/app.py
```

---

## Run Tests

```bash
pytest
```

---

## Dashboard Modules

### 1. Scenario Comparison

Compare facility energy across hardware and workload scenarios.

### 2. Optimization Simulator

Evaluate how batching, quantization, pruning, and caching affect energy, cost, carbon, and latency.

### 3. Sensitivity Analysis

Explore how PUE and regional carbon intensity affect results.

### 4. Methodology

Review the equations behind the estimates.

---

## Core Equations

### IT Energy

```text
IT Energy = (Active Power × Active Hours + Idle Power × Idle Hours) / 1000
```

### Facility Energy

```text
Facility Energy = IT Energy × PUE
```

### Carbon Emissions

```text
Carbon = Facility Energy × Grid Carbon Intensity
```

### Electricity Cost

```text
Cost = Facility Energy × Electricity Price
```

---

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Matplotlib
- Pytest

---

## Relevance

This project is relevant to:

- AI engineering
- ML infrastructure
- AI energy efficiency
- Data center analytics
- Sustainability analytics
- MLOps and inference optimization
- Technical research and dashboard development

---

## Important Limitation

The dashboard is a scenario-analysis tool. It does not measure real provider telemetry and should not be interpreted as actual energy consumption for any specific company or deployed model.

The goal is to demonstrate a transparent, reproducible methodology for reasoning about AI inference energy and optimization trade-offs.

---

## Author

Ashiqur Rahman Rahul  
AI Research Analyst | AI Systems, Energy & Infrastructure Analysis | Embedded Systems  
Berlin, Germany
