# Methodology

This project estimates AI inference energy using a transparent scenario model.

## Scope

The dashboard estimates inference-side energy, carbon, and electricity cost across workload, hardware, facility, region, and optimization scenarios.

It is not a telemetry system and does not claim to represent any specific provider.

## Core Equation

```text
Facility Energy = IT Energy × PUE
```

Where:

```text
IT Energy = (Active Power × Active Hours + Idle Power × Idle Hours) / 1000
```

Active power is estimated as:

```text
Active Power = GPU TDP × Utilization × Optimization Energy Multiplier
```

Carbon is estimated as:

```text
Carbon = Facility Energy × Grid Carbon Intensity
```

Cost is estimated as:

```text
Cost = Facility Energy × Electricity Price
```

## Data Layers

### Public reference assumptions

- GPU maximum power values are based on public product materials where available.
- PUE reference includes the Uptime Institute 2024 industry average.
- Carbon intensity references are taken from public electricity/carbon reporting sources.

### Synthetic scenario assumptions

- Workload throughput
- Average latency
- Optimization multipliers
- Cache hit rate
- Utilization level

These are adjustable modelling assumptions designed for sensitivity analysis.

## Why this matters

AI inference energy is not only a hardware problem. It depends on:

- model size
- request volume
- batching
- utilization
- idle power
- data center PUE
- regional electricity carbon intensity
- optimization strategy
