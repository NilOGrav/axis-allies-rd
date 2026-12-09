---
tech_id: "L.1.05"
aliases:
  - "L.1.05"
tags:
  - domain/land
  - tier/1
  - module/core
  - type/upgrade
domain_code: "L"
tier: 1
domain: "Land"
name: "Mechanized Logistics"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "TANK"
  - "INFANTRY"
unit_id:
  - "Tanks"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Land tier 1 (applies to every member)"
---

# L.1.05 Mechanized Logistics

## Description

Tanks may blitz through 1 additional territory if unoccupied.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Land tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
