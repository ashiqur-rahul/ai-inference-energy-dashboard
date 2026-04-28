import sys
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))

from data_loader import load_data
from energy_model import estimate_energy, run_scenario_grid

st.set_page_config(
    page_title="AI Inference Energy Dashboard",
    page_icon="⚡",
    layout="wide",
)

hardware, workloads, regions, infra, opts = load_data()

st.title("⚡ AI Inference Energy Efficiency Dashboard")
st.caption("Scenario-based energy, carbon, cost, latency, and optimization analysis for AI inference workloads.")

with st.expander("About this project and data credibility", expanded=False):
    st.markdown("""
This dashboard combines **public hardware and facility reference assumptions** with **synthetic workload scenarios**.
It is designed as a transparent analytics demo, not as a provider-specific measurement tool.

**Real-world/public reference layer:**
- GPU TDP values from public NVIDIA product materials.
- PUE reference from Uptime Institute's 2024 Global Data Center Survey.
- Carbon intensity references from Ember, EPA/eGRID-style factors, and public energy reporting.

**Scenario layer:**
- Workload throughput, latency, utilization, cache hit rate, and optimization multipliers are synthetic assumptions.
- These values are adjustable and intended for sensitivity analysis.
""")

st.sidebar.header("Scenario Controls")
st.sidebar.markdown("### Data Transparency")
st.sidebar.caption("Public hardware & energy references + scenario-based modelling")

monthly_requests = st.sidebar.slider(
    "Monthly inference requests",
    min_value=100_000,
    max_value=100_000_000,
    value=10_000_000,
    step=100_000,
)

utilization = st.sidebar.slider(
    "Average GPU utilization",
    min_value=0.10,
    max_value=0.95,
    value=0.55,
    step=0.05,
)

selected_workload = st.sidebar.selectbox("Workload", workloads["workload"])
selected_hardware = st.sidebar.selectbox("Hardware", hardware["hardware"], index=list(hardware["hardware"]).index("NVIDIA A100 PCIe 80GB"))
selected_region = st.sidebar.selectbox("Region", regions["region"], index=list(regions["region"]).index("Germany"))
selected_facility = st.sidebar.selectbox("Facility profile / PUE", infra["facility_profile"], index=list(infra["facility_profile"]).index("Industry Average"))
selected_optimization = st.sidebar.selectbox("Optimization", opts["optimization"])

workload_row = workloads.loc[workloads["workload"] == selected_workload].iloc[0]
hardware_row = hardware.loc[hardware["hardware"] == selected_hardware].iloc[0]
region_row = regions.loc[regions["region"] == selected_region].iloc[0]
infra_row = infra.loc[infra["facility_profile"] == selected_facility].iloc[0]
opt_row = opts.loc[opts["optimization"] == selected_optimization].iloc[0]

result = estimate_energy(
    workload_row,
    hardware_row,
    region_row,
    infra_row,
    opt_row,
    monthly_requests,
    utilization,
)

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Facility Energy", f"{result.facility_energy_kwh:,.1f} kWh/month")
c2.metric("IT Energy", f"{result.it_energy_kwh:,.1f} kWh/month")
c3.metric("Carbon", f"{result.carbon_kgco2:,.1f} kgCO₂/month")
c4.metric("Electricity Cost", f"${result.electricity_cost_usd:,.0f}/month")
c5.metric("Energy / 1k req.", f"{result.energy_per_1000_requests_wh:,.2f} Wh")

tab1, tab2, tab3, tab4 = st.tabs([
    "Scenario Comparison",
    "Optimization Simulator",
    "Sensitivity Analysis",
    "Methodology"
])

with tab1:
    st.subheader("Hardware and workload comparison")
    grid = run_scenario_grid(
        hardware, workloads, regions, infra, opts,
        monthly_requests=monthly_requests,
        utilization=utilization,
        region_name=selected_region,
        facility_profile=selected_facility,
    )

    baseline = grid[grid["optimization"] == "Baseline"]

    fig1 = px.bar(
        baseline,
        x="hardware",
        y="facility_energy_kwh",
        color="workload",
        barmode="group",
        title="Facility energy by hardware and workload",
        labels={"facility_energy_kwh": "Facility energy (kWh/month)"}
    )
    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.scatter(
        baseline,
        x="estimated_latency_seconds",
        y="energy_per_1000_requests_wh",
        color="hardware",
        size="facility_energy_kwh",
        hover_data=["workload"],
        title="Latency vs energy per 1,000 requests",
        labels={
            "estimated_latency_seconds": "Estimated latency (seconds)",
            "energy_per_1000_requests_wh": "Wh per 1,000 requests"
        }
    )
    st.plotly_chart(fig2, use_container_width=True)

with tab2:
    st.subheader("Optimization impact")
    opt_grid = grid[
        (grid["hardware"] == selected_hardware)
        & (grid["workload"] == selected_workload)
    ]

    fig3 = px.bar(
        opt_grid,
        x="optimization",
        y="facility_energy_kwh",
        color="optimization",
        title=f"Optimization impact for {selected_workload} on {selected_hardware}",
        labels={"facility_energy_kwh": "Facility energy (kWh/month)"}
    )
    st.plotly_chart(fig3, use_container_width=True)

    st.dataframe(
        opt_grid[[
            "optimization",
            "facility_energy_kwh",
            "carbon_kgco2",
            "electricity_cost_usd",
            "energy_per_1000_requests_wh",
            "estimated_latency_seconds",
        ]].sort_values("facility_energy_kwh"),
        use_container_width=True,
    )

with tab3:
    st.subheader("PUE and carbon sensitivity")
    pue_range = [1.1, 1.2, 1.35, 1.56, 1.8, 2.0]
    sensitivity_rows = []
    for pue in pue_range:
        temp_infra = infra_row.copy()
        temp_infra["pue"] = pue
        temp_result = estimate_energy(
            workload_row, hardware_row, region_row,
            temp_infra, opt_row,
            monthly_requests, utilization
        )
        sensitivity_rows.append(temp_result.__dict__)

    sens_df = pd.DataFrame(sensitivity_rows)
    fig4 = px.line(
        sens_df,
        x="facility_profile",
        y="facility_energy_kwh",
        markers=True,
        title="Facility energy sensitivity to PUE",
    )
    fig4.update_xaxes(title="Facility profile label")
    fig4.update_yaxes(title="Facility energy (kWh/month)")
    st.plotly_chart(fig4, use_container_width=True)

    region_rows = []
    for _, r in regions.iterrows():
        temp_result = estimate_energy(
            workload_row, hardware_row, r,
            infra_row, opt_row,
            monthly_requests, utilization
        )
        region_rows.append(temp_result.__dict__)
    region_df = pd.DataFrame(region_rows)

    fig5 = px.bar(
        region_df,
        x="region",
        y="carbon_kgco2",
        color="region",
        title="Carbon impact by electricity region",
        labels={"carbon_kgco2": "kgCO₂/month"}
    )
    st.plotly_chart(fig5, use_container_width=True)

with tab4:
    st.subheader("Methodology")
    st.markdown("""
### Core equations

**Average active power**
```text
Active Power = GPU TDP × Utilization × Optimization Energy Multiplier
```

**IT energy**
```text
IT Energy = (Active Power × Active Hours + Idle Power × Idle Hours) / 1000
```

**Facility energy**
```text
Facility Energy = IT Energy × PUE
```

**Carbon**
```text
Carbon = Facility Energy × Grid Carbon Intensity
```

**Cost**
```text
Cost = Facility Energy × Electricity Price
```

### Interpretation

This dashboard is intentionally transparent. It is a scenario simulator, not a direct telemetry system.
The goal is to show how AI inference energy depends on workload, hardware, utilization, facility overhead, carbon intensity, and optimization techniques.
""")

st.divider()
st.markdown("### Current Scenario Details")
st.json(result.__dict__)

# ---- ADD THIS BELOW ----

st.divider()
st.markdown("## References")

st.markdown("""
**Hardware Power (NVIDIA):**
- T4: 70W  
- A100 PCIe: 300W  
- H100 PCIe: 350W  
- H100 SXM: up to 700W  

Sources:
- https://www.nvidia.com/
- https://www.nvidia.com/en-us/data-center/

**Data Center Efficiency:**
- Uptime Institute Global Data Center Survey 2024  
- Average PUE: 1.56  

**Carbon Intensity:**
- Ember Global Electricity Review 2024  
- Germany: ~371 gCO₂/kWh  
- Global: ~480 gCO₂/kWh  

Note: This dashboard combines public reference data with scenario-based modeling assumptions.
""")