---
tech_id: "M.2.03"
aliases:
  - "M.2.03"
tags:
  - domain/manufacturing
  - tier/2
  - module/core
  - type/upgrade
domain_code: "M"
tier: 2
domain: "Manufacturing"
name: "Increased Factory Production"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "NUCLEAR"
  - "CARRIER"
  - "FIGHTER"
  - "PRODUCTION"
  - "BATTLESHIP"
  - "INFANTRY"
  - "ROCKET"
unit_id:
  - "Industrial Complex"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "M.1.02"
      - "M.1.05"
---

# M.2.03 Increased Factory Production

## Description

Major industrial complexes can mobilize +2 units, and minor ones can mobilize +1 units.

## Dependencies

### Requirement group 1 — any one

- [[M.1.02 War Bonds Campaign]]
- [[M.1.05 Supply Chain Optimization]]
