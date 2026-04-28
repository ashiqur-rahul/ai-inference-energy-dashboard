import pandas as pd
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))

from data_loader import load_data
from energy_model import estimate_energy

def test_energy_estimate_positive():
    hardware, workloads, regions, infra, opts = load_data()
    result = estimate_energy(
        workloads.iloc[0],
        hardware.iloc[1],
        regions.iloc[0],
        infra.iloc[0],
        opts.iloc[0],
        monthly_requests=1_000_000,
        utilization=0.5,
    )
    assert result.facility_energy_kwh > 0
    assert result.carbon_kgco2 > 0
    assert result.electricity_cost_usd > 0

def test_optimization_reduces_energy():
    hardware, workloads, regions, infra, opts = load_data()
    baseline = opts.loc[opts["optimization"] == "Baseline"].iloc[0]
    quant = opts.loc[opts["optimization"] == "INT8 Quantization"].iloc[0]

    r1 = estimate_energy(workloads.iloc[1], hardware.iloc[3], regions.iloc[0], infra.iloc[2], baseline, 5_000_000, 0.6)
    r2 = estimate_energy(workloads.iloc[1], hardware.iloc[3], regions.iloc[0], infra.iloc[2], quant, 5_000_000, 0.6)

    assert r2.facility_energy_kwh < r1.facility_energy_kwh
