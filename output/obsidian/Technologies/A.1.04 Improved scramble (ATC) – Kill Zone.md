---
tech_id: "A.1.04"
aliases:
  - "A.1.04"
tags:
  - domain/air
  - tier/1
  - module/core
  - type/upgrade
domain_code: "A"
tier: 1
domain: "Air"
name: "Improved scramble (ATC) – Kill Zone"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "FIGHTER"
  - "TBOMBER"
unit_id:
  - "Fighters"
  - "Tactical Bombers"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "A.2.02"
  - group: 2
    mode: "required"
    alternatives:
      - "A.3.01"
  - group: 3
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Air tier 1 (applies to every member)"
---

# A.1.04 Improved scramble (ATC) – Kill Zone

## Description

Scramble may now be performed by +1 eligible units in total.

## Dependencies

### Requirement group 1 — required

- [[A.2.02 Improved scramble (ATC) – Upgraded]]

### Requirement group 2 — required

- [[A.3.01 Aviation Research Centre]]

### Requirement group 3 — required

*dependency of the whole cluster Air tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
