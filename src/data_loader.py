from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"

def load_data():
    hardware = pd.read_csv(DATA_DIR / "hardware_specs.csv")
    workloads = pd.read_csv(DATA_DIR / "workload_scenarios.csv")
    regions = pd.read_csv(DATA_DIR / "region_energy_factors.csv")
    infrastructure = pd.read_csv(DATA_DIR / "infrastructure_profiles.csv")
    optimizations = pd.read_csv(DATA_DIR / "optimization_scenarios.csv")
    return hardware, workloads, regions, infrastructure, optimizations
