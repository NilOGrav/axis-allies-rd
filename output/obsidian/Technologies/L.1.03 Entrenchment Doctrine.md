---
tech_id: "L.1.03"
aliases:
  - "L.1.03"
tags:
  - domain/land
  - tier/1
  - module/core
  - type/upgrade
domain_code: "L"
tier: 1
domain: "Land"
name: "Entrenchment Doctrine"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "NUCLEAR"
  - "BUNKER"
  - "TANK"
  - "INFANTRY"
unit_id:
  - "Infantry"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Land tier 1 (applies to every member)"
---

# L.1.03 Entrenchment Doctrine

## Description

Last infantry defending in original territories may absorb 1 extra hit before removal.

## Flavour text

Makes homeland defense slightly stickier.

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Land tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
