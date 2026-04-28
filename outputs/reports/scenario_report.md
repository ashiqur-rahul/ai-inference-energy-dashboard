# Scenario Report

This report is generated from the project scenario model.

## Top 5 lowest energy-per-1000-request baseline combinations

| workload           | hardware          |   energy_per_1000_requests_wh |   facility_energy_kwh |   carbon_kgco2 |
|:-------------------|:------------------|------------------------------:|----------------------:|---------------:|
| Embedding Model    | Jetson AGX Xavier |                       1.87902 |               18.7902 |        6.97116 |
| Small LLM Chat     | Jetson AGX Xavier |                       1.87902 |               18.7902 |        6.97116 |
| Large LLM Chat     | Jetson AGX Xavier |                       1.87902 |               18.7902 |        6.97116 |
| Medium LLM Chat    | Jetson AGX Xavier |                       1.87902 |               18.7902 |        6.97116 |
| RAG Query Pipeline | Jetson AGX Xavier |                       1.87902 |               18.7902 |        6.97116 |

## Important interpretation note

Hardware power values are based on public specifications where available. Workload throughput, latency, and optimization effects are scenario assumptions for demonstration. This project is not a provider-specific measurement system.