---
tech_id: "A.4.04"
aliases:
  - "A.4.04"
tags:
  - domain/air
  - tier/4
  - module/core
  - type/upgrade
domain_code: "A"
tier: 4
domain: "Air"
name: "Carpet Bombing"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "SBOMBER"
  - "TBOMBER"
unit_id:
  - "Tactical Bombers"
  - "Strategic Bombers"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "A.2.03"
  - group: 2
    mode: "required"
    alternatives:
      - "A.3.01"
    via: "dependency of the whole cluster Air tier 4 (applies to every member)"
---

# A.4.04 Carpet Bombing

## Description

Bombers gain Bombing Troops: Bombers can bomb armies in enemy territories just as facilities, every hit removes one troop from the territory (or does one damage if a unit has multiple damage points). If the army under attack has AAA-units, they may defend.

## Dependencies

### Requirement group 1 — required

- [[A.2.03 Bombing Calibration]]

### Requirement group 2 — required

*dependency of the whole cluster Air tier 4 (applies to every member)*

- [[A.3.01 Aviation Research Centre]]
