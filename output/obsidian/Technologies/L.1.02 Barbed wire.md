---
tech_id: "L.1.02"
aliases:
  - "L.1.02"
tags:
  - domain/land
  - tier/1
  - module/core
  - type/unit
domain_code: "L"
tier: 1
domain: "Land"
name: "Barbed wire"
type: "Unit"
module: "CORE"
category: ""
path:
  - "NUCLEAR"
  - "BUNKER"
  - "TANK"
  - "INFANTRY"
unit_id:
  - "Barbed wire"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Land tier 1 (applies to every member)"
---

# L.1.02 Barbed wire

## Description

Infantry movement penalty -1 => can be zero!. Purchase cost per barbed wire is 1 IPC.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Land tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
