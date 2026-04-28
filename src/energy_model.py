from dataclasses import dataclass
import pandas as pd

HOURS_PER_MONTH = 730

@dataclass
class EnergyResult:
    workload: str
    hardware: str
    region: str
    facility_profile: str
    optimization: str
    monthly_requests: int
    avg_power_watts: float
    it_energy_kwh: float
    facility_energy_kwh: float
    carbon_kgco2: float
    electricity_cost_usd: float
    energy_per_1000_requests_wh: float
    estimated_latency_seconds: float

def estimate_energy(
    workload_row,
    hardware_row,
    region_row,
    infrastructure_row,
    optimization_row,
    monthly_requests: int,
    utilization: float,
):
    """
    Estimate monthly inference energy using a transparent scenario model.

    This is not a provider-specific measurement. It combines public hardware power
    values with synthetic workload/throughput assumptions to demonstrate inference
    energy analysis.
    """
    utilization = max(0.01, min(float(utilization), 1.0))
    cache_hit_rate = float(optimization_row["cache_hit_rate"])
    effective_requests = monthly_requests * (1 - cache_hit_rate)

    # Workload throughput adjusted by compute intensity and optimization efficiency.
    baseline_rph = float(hardware_row["baseline_requests_per_hour"])
    compute_intensity = float(workload_row["relative_compute_intensity"])
    pipeline_overhead = float(workload_row["pipeline_overhead_factor"])
    optimization_energy_multiplier = float(optimization_row["energy_multiplier"])
    optimization_latency_multiplier = float(optimization_row["latency_multiplier"])

    effective_rph = baseline_rph / (compute_intensity * pipeline_overhead)
    required_active_hours = effective_requests / max(effective_rph, 1)

    active_power = float(hardware_row["tdp_watts"]) * utilization * optimization_energy_multiplier
    idle_power = float(hardware_row["idle_watts"])

    active_hours = min(HOURS_PER_MONTH, required_active_hours)
    idle_hours = max(0, HOURS_PER_MONTH - active_hours)

    it_energy_kwh = ((active_power * active_hours) + (idle_power * idle_hours)) / 1000
    facility_energy_kwh = it_energy_kwh * float(infrastructure_row["pue"])

    carbon_kgco2 = facility_energy_kwh * float(region_row["carbon_intensity_gco2_per_kwh"]) / 1000
    electricity_cost_usd = facility_energy_kwh * float(region_row["electricity_price_usd_per_kwh"])

    energy_per_1000_requests_wh = (facility_energy_kwh * 1000 / max(monthly_requests, 1)) * 1000
    estimated_latency_seconds = float(workload_row["latency_seconds_baseline"]) * optimization_latency_multiplier

    return EnergyResult(
        workload=workload_row["workload"],
        hardware=hardware_row["hardware"],
        region=region_row["region"],
        facility_profile=infrastructure_row["facility_profile"],
        optimization=optimization_row["optimization"],
        monthly_requests=int(monthly_requests),
        avg_power_watts=float((active_power * active_hours + idle_power * idle_hours) / HOURS_PER_MONTH),
        it_energy_kwh=float(it_energy_kwh),
        facility_energy_kwh=float(facility_energy_kwh),
        carbon_kgco2=float(carbon_kgco2),
        electricity_cost_usd=float(electricity_cost_usd),
        energy_per_1000_requests_wh=float(energy_per_1000_requests_wh),
        estimated_latency_seconds=float(estimated_latency_seconds),
    )

def run_scenario_grid(
    hardware_df: pd.DataFrame,
    workload_df: pd.DataFrame,
    region_df: pd.DataFrame,
    infra_df: pd.DataFrame,
    opt_df: pd.DataFrame,
    monthly_requests: int = 10_000_000,
    utilization: float = 0.55,
    region_name: str = "Germany",
    facility_profile: str = "Industry Average",
):
    region_row = region_df.loc[region_df["region"] == region_name].iloc[0]
    infra_row = infra_df.loc[infra_df["facility_profile"] == facility_profile].iloc[0]

    rows = []
    for _, workload_row in workload_df.iterrows():
        for _, hardware_row in hardware_df.iterrows():
            for _, opt_row in opt_df.iterrows():
                result = estimate_energy(
                    workload_row,
                    hardware_row,
                    region_row,
                    infra_row,
                    opt_row,
                    monthly_requests,
                    utilization,
                )
                rows.append(result.__dict__)
    return pd.DataFrame(rows)
