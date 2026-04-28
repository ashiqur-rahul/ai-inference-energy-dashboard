from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

from data_loader import load_data
from energy_model import run_scenario_grid

ROOT = Path(__file__).resolve().parents[1]
OUT_FIG = ROOT / "outputs" / "figures"
OUT_REP = ROOT / "outputs" / "reports"
OUT_FIG.mkdir(parents=True, exist_ok=True)
OUT_REP.mkdir(parents=True, exist_ok=True)

def save_bar(df, x, y, title, filename, xlabel=None, ylabel=None, top_n=None):
    plot_df = df.copy()
    if top_n:
        plot_df = plot_df.sort_values(y, ascending=False).head(top_n)
    plt.figure(figsize=(11, 6))
    plt.bar(plot_df[x], plot_df[y])
    plt.xticks(rotation=35, ha="right")
    plt.title(title)
    plt.xlabel(xlabel or x)
    plt.ylabel(ylabel or y)
    plt.tight_layout()
    plt.savefig(OUT_FIG / filename, dpi=220, bbox_inches="tight")
    plt.close()

def main():
    hardware, workloads, regions, infra, opts = load_data()
    results = run_scenario_grid(
        hardware, workloads, regions, infra, opts,
        monthly_requests=10_000_000,
        utilization=0.55,
        region_name="Germany",
        facility_profile="Industry Average",
    )
    results.to_csv(OUT_REP / "scenario_results.csv", index=False)

    baseline = results[results["optimization"] == "Baseline"]

    hw_summary = baseline.groupby("hardware", as_index=False)["facility_energy_kwh"].mean()
    save_bar(
        hw_summary, "hardware", "facility_energy_kwh",
        "Average Monthly Facility Energy by Hardware Scenario",
        "energy_by_hardware.png",
        ylabel="Facility energy (kWh/month)"
    )

    wl_summary = baseline.groupby("workload", as_index=False)["facility_energy_kwh"].mean()
    save_bar(
        wl_summary, "workload", "facility_energy_kwh",
        "Average Monthly Facility Energy by Workload Scenario",
        "energy_by_workload.png",
        ylabel="Facility energy (kWh/month)"
    )

    opt_summary = results.groupby("optimization", as_index=False)["facility_energy_kwh"].mean()
    save_bar(
        opt_summary, "optimization", "facility_energy_kwh",
        "Average Monthly Facility Energy by Optimization Scenario",
        "optimization_impact.png",
        ylabel="Facility energy (kWh/month)"
    )

    carbon_summary = baseline.groupby("hardware", as_index=False)["carbon_kgco2"].mean()
    save_bar(
        carbon_summary, "hardware", "carbon_kgco2",
        "Average Monthly Carbon Emissions by Hardware Scenario",
        "carbon_by_hardware.png",
        ylabel="kgCO2/month"
    )

    latency_energy = baseline[["workload", "hardware", "facility_energy_kwh", "estimated_latency_seconds"]]
    plt.figure(figsize=(9, 6))
    plt.scatter(latency_energy["estimated_latency_seconds"], latency_energy["facility_energy_kwh"])
    for _, row in latency_energy.sample(min(15, len(latency_energy)), random_state=42).iterrows():
        plt.text(row["estimated_latency_seconds"], row["facility_energy_kwh"], row["hardware"][:10], fontsize=7)
    plt.title("Latency vs Estimated Facility Energy")
    plt.xlabel("Estimated latency (seconds)")
    plt.ylabel("Facility energy (kWh/month)")
    plt.tight_layout()
    plt.savefig(OUT_FIG / "latency_energy_scatter.png", dpi=220, bbox_inches="tight")
    plt.close()

    # Summary report
    best = baseline.sort_values("energy_per_1000_requests_wh").head(5)
    report = [
        "# Scenario Report",
        "",
        "This report is generated from the project scenario model.",
        "",
        "## Top 5 lowest energy-per-1000-request baseline combinations",
        "",
        best[["workload", "hardware", "energy_per_1000_requests_wh", "facility_energy_kwh", "carbon_kgco2"]].to_markdown(index=False),
        "",
        "## Important interpretation note",
        "",
        "Hardware power values are based on public specifications where available. Workload throughput, latency, and optimization effects are scenario assumptions for demonstration. This project is not a provider-specific measurement system.",
    ]
    (OUT_REP / "scenario_report.md").write_text("\n".join(report), encoding="utf-8")

    print("Outputs generated successfully.")

if __name__ == "__main__":
    main()
