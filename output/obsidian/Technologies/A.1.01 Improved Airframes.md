---
tech_id: "A.1.01"
aliases:
  - "A.1.01"
tags:
  - domain/air
  - tier/1
  - module/core
  - type/upgrade
domain_code: "A"
tier: 1
domain: "Air"
name: "Improved Airframes"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "FIGHTER"
unit_id:
  - "Fighters"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Air tier 1 (applies to every member)"
---

# A.1.01 Improved Airframes

## Description

Fighters defend at +1 first round per battle.

## Flavour text

Small durability increase.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Air tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
