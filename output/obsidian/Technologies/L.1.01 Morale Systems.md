---
tech_id: "L.1.01"
aliases:
  - "L.1.01"
tags:
  - domain/land
  - tier/1
  - module/core
  - type/bonus
domain_code: "L"
tier: 1
domain: "Land"
name: "Morale Systems"
type: "Bonus"
module: "CORE"
category: ""
path:
  - "TANK"
  - "INFANTRY"
unit_id: []
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Land tier 1 (applies to every member)"
---

# L.1.01 Morale Systems

## Description

Once per turn, one battle may ignore the first land unit casualty taken.

## Flavour text

Represents cohesion under fire.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Land tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
