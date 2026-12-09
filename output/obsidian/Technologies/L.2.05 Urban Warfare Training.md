---
tech_id: "L.2.05"
aliases:
  - "L.2.05"
tags:
  - domain/land
  - tier/2
  - module/core
  - type/upgrade
domain_code: "L"
tier: 2
domain: "Land"
name: "Urban Warfare Training"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "TANK"
  - "INFANTRY"
unit_id:
  - "Infantry"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "L.1.01"
      - "L.1.05"
---

# L.2.05 Urban Warfare Training

## Description

Infantry defend at +1 in Capitol territories.

## Dependencies

### Requirement group 1 — any one

- [[L.1.01 Morale Systems]]
- [[L.1.05 Mechanized Logistics]]
