---
tech_id: "E.5.04"
aliases:
  - "E.5.04"
tags:
  - domain/energy
  - tier/5
  - module/core
  - type/upgrade
domain_code: "E"
tier: 5
domain: "Energy"
name: "Recycle Station"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "NUCLEAR"
  - "FIGHTER"
  - "ROCKET"
  - "RAIL"
  - "SUBS"
  - "BATTLESHIP"
unit_id:
  - "Industrial Complex"
  - "Naval base"
  - "Seaplane base"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "E.3.02"
      - "E.4.05"
---

# E.5.04 Recycle Station

## Description

Remove existing units from board within same space as shipyards or factories in order to obtain X amount of aluminium/steel per unit type.

## Dependencies

### Requirement group 1 — any one

- [[E.3.02 Advanced Metallurgy]]
- [[E.4.05 Heavy Armor Production]]
