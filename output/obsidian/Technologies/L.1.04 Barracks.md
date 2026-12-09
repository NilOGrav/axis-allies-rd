---
tech_id: "L.1.04"
aliases:
  - "L.1.04"
tags:
  - domain/land
  - tier/1
  - module/core
  - type/facility
domain_code: "L"
tier: 1
domain: "Land"
name: "Barracks"
type: "Facility"
module: "CORE"
category: ""
path:
  - "NUCLEAR"
  - "BUNKER"
  - "TANK"
  - "INFANTRY"
unit_id:
  - "Barracks"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Land tier 1 (applies to every member)"
---

# L.1.04 Barracks

## Description

Produce regular infantry (not specialized units) at the cost of 3 IPC.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Land tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
