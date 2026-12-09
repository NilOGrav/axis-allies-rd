---
tech_id: "A.2.02"
aliases:
  - "A.2.02"
tags:
  - domain/air
  - tier/2
  - module/core
  - type/upgrade
domain_code: "A"
tier: 2
domain: "Air"
name: "Improved scramble (ATC) – Upgraded"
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
    mode: "any one"
    alternatives:
      - "A.1.01"
      - "A.1.04"
  - group: 2
    mode: "any one"
    alternatives:
      - "A.1.01"
      - "A.1.02"
      - "A.1.03"
      - "A.1.04"
    via: "any member of Air tier 1; dependency of the whole cluster Air tier 2 (applies to every member)"
---

# A.2.02 Improved scramble (ATC) – Upgraded

## Description

Scramble may now be performed by +1 eligible units in total.

## Dependencies

### Requirement group 1 — any one

- [[A.1.01 Improved Airframes]]
- [[A.1.04 Improved scramble (ATC) – Kill Zone]]

### Requirement group 2 — any one

*any member of Air tier 1; dependency of the whole cluster Air tier 2 (applies to every member)*

- [[A.1.01 Improved Airframes]]
- [[A.1.02 Air Transport Doctrine]]
- [[A.1.03 Zeppelin development]]
- [[A.1.04 Improved scramble (ATC) – Kill Zone]]
