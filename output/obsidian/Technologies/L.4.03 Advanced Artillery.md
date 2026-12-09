---
tech_id: "L.4.03"
aliases:
  - "L.4.03"
tags:
  - domain/land
  - tier/4
  - module/core
  - type/upgrade
domain_code: "L"
tier: 4
domain: "Land"
name: "Advanced Artillery"
type: "Upgrade"
module: "CORE"
category: "KEYSTONE"
path:
  - "RAIL"
  - "TANK"
  - "INFANTRY"
unit_id:
  - "Artillery"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "L.2.01"
      - "L.2.03"
      - "L.2.04"
  - group: 2
    mode: "required"
    alternatives:
      - "L.3.01"
    via: "dependency of the whole cluster Land tier 4 (applies to every member)"
---

# L.4.03 Advanced Artillery

## Description

Each of your artillery units can now provide greater support on Combined Arms. One artillery unit can support up to 2 infantry units.

## Dependencies

### Requirement group 1 — any one

- [[L.2.01 Czech hedgehogs]]
- [[L.2.03 Minefield]]
- [[L.2.04 Tank Destroyers]]

### Requirement group 2 — required

*dependency of the whole cluster Land tier 4 (applies to every member)*

- [[L.3.01 Land Warfare Studies Centre]]
