---
tech_id: "M.1.02"
aliases:
  - "M.1.02"
tags:
  - domain/manufacturing
  - tier/1
  - module/core
  - type/bonus
domain_code: "M"
tier: 1
domain: "Manufacturing"
name: "War Bonds Campaign"
type: "Bonus"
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
unit_id: []
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Manufacturing tier 1 (applies to every member)"
---

# M.1.02 War Bonds Campaign

## Description

During your Collect Income phase, roll a d6 and collect that many additional IPCs.

## Flavour text

Stable minor economy boost.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Manufacturing tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
