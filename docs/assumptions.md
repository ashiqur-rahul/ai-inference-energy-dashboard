# Assumptions

This project intentionally separates real-world public references from scenario assumptions.

## Public or real-world reference layer

The following are based on public sources:

- NVIDIA T4 maximum power: 70 W
- NVIDIA A100 PCIe 80GB maximum TDP: 300 W
- NVIDIA H100 PCIe maximum TDP: 350 W
- NVIDIA H100 SXM configurable TDP up to 700 W
- Uptime Institute 2024 average data center PUE: 1.56
- Global electricity carbon intensity: 480 gCO₂/kWh, based on Ember global electricity review
- Germany electricity carbon intensity: 371 gCO₂/kWh, based on Ember European electricity review

## Scenario layer

The following are synthetic assumptions:

- Requests per hour by hardware
- Workload compute intensity
- Workload latency
- Optimization multipliers
- Cache hit rates
- Electricity prices

These assumptions are used to demonstrate methodology and scenario analysis.
