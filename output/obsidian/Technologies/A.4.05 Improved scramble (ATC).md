---
tech_id: "A.4.05"
aliases:
  - "A.4.05"
tags:
  - domain/air
  - tier/4
  - module/core
  - type/upgrade
domain_code: "A"
tier: 4
domain: "Air"
name: "Improved scramble (ATC)"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "FIGHTER"
  - "TBOMBER"
unit_id:
  - "Fighters"
  - "Tactical Bombers"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "A.3.01"
    via: "dependency of the whole cluster Air tier 4 (applies to every member)"
---

# A.4.05 Improved scramble (ATC)

## Description

Scramble may now be performed by +1 eligible units in total.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Air tier 4 (applies to every member)*

- [[A.3.01 Aviation Research Centre]]
