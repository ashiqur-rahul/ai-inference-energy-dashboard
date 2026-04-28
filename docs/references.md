# References

This project uses public reference assumptions and transparent scenario assumptions.

## Hardware power references

1. NVIDIA T4 Tensor Core GPU Product Brief  
   T4 has a 70 W maximum power limit.  
   https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/tesla-product-literature/T4%20Product%20Brief.pdf

2. NVIDIA A100 80GB PCIe Product Brief  
   A100 80GB PCIe has a maximum TDP level of 300 W.  
   https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/a100/pdf/PB-10577-001_v02.pdf

3. NVIDIA H100 PCIe Product Brief  
   H100 PCIe operates up to a maximum TDP of 350 W.  
   https://www.nvidia.com/content/dam/en-zz/Solutions/gtcs22/data-center/h100/PB-11133-001_v01.pdf

4. NVIDIA H100 product page  
   H100 SXM configurable TDP up to 700 W and PCIe around 350 to 400 W.  
   https://www.nvidia.com/en-us/data-center/h100/

## Facility efficiency references

5. Uptime Institute Global Data Center Survey 2024  
   Reports industry average PUE of 1.56.  
   https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/2024.GlobalDataCenterSurvey.Report.pdf

## Carbon intensity references

6. Ember Global Electricity Review 2024  
   Global electricity carbon intensity in 2023: 480 gCO₂/kWh.  
   https://ember-energy.org/latest-insights/global-electricity-review-2024/global-electricity-trends/

7. Ember European Electricity Review 2024  
   Germany electricity carbon intensity reported around 371 gCO₂/kWh.  
   https://ember-energy.org/app/uploads/2024/10/European-Electricity-Review-2024.pdf

8. US EPA eGRID  
   eGRID provides emissions data for the environmental characteristics of electricity generation in the United States.  
   https://www.epa.gov/egrid

## Important note

This repository is a scenario-based analytics project. It uses public reference values where available and clearly labelled synthetic assumptions for workload behavior.
