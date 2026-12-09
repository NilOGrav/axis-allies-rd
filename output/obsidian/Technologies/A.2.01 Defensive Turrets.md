---
tech_id: "A.2.01"
aliases:
  - "A.2.01"
tags:
  - domain/air
  - tier/2
  - module/core
  - type/upgrade
domain_code: "A"
tier: 2
domain: "Air"
name: "Defensive Turrets"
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
    mode: "any one"
    alternatives:
      - "A.1.01"
      - "A.1.02"
      - "A.1.03"
      - "A.1.04"
    via: "any member of Air tier 1; dependency of the whole cluster Air tier 2 (applies to every member)"
---

# A.2.01 Defensive Turrets

## Description

When participating in a bombing raid (strategic or tactical) bombers may fire defensively during interception.

## Flavour text

Survivability

## Dependencies

### Requirement group 1 — any one

*any member of Air tier 1; dependency of the whole cluster Air tier 2 (applies to every member)*

- [[A.1.01 Improved Airframes]]
- [[A.1.02 Air Transport Doctrine]]
- [[A.1.03 Zeppelin development]]
- [[A.1.04 Improved scramble (ATC) – Kill Zone]]
