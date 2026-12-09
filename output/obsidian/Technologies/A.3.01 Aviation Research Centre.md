---
tech_id: "A.3.01"
aliases:
  - "A.3.01"
tags:
  - domain/air
  - tier/3
  - module/core
  - type/facility
domain_code: "A"
tier: 3
domain: "Air"
name: "Aviation Research Centre"
type: "Facility"
module: "CORE"
category: "RCENTRE"
path:
  - "NUCLEAR"
  - "SBOMBER"
  - "TBOMBER"
  - "AIRSHIP"
  - "INFANTRY"
  - "FIGHTER"
unit_id:
  - "Research Centre"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "A.2.01"
      - "A.2.02"
      - "A.2.03"
      - "A.2.04"
    via: "any member of Air tier 2"
---

# A.3.01 Aviation Research Centre

## Description

You now have developed the Aviation Research Facility and may place it in one of your original territories. One time bonus: during your Mobilization Phase you may add one air unit  for free.

## Flavour text

Enables Research for Air Units.

## Dependencies

### Requirement group 1 — any one

*any member of Air tier 2*

- [[A.2.01 Defensive Turrets]]
- [[A.2.02 Improved scramble (ATC) – Upgraded]]
- [[A.2.03 Bombing Calibration]]
- [[A.2.04 Strategic Airship Movement]]
