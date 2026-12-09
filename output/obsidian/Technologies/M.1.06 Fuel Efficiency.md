---
tech_id: "M.1.06"
aliases:
  - "M.1.06"
tags:
  - domain/manufacturing
  - tier/1
  - module/oil
  - type/bonus
domain_code: "M"
tier: 1
domain: "Manufacturing"
name: "Fuel Efficiency"
type: "Bonus"
module: "OIL"
category: ""
path:
  - "OIL"
unit_id: []
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "R.0.01"
    via: "dependency of the whole cluster Manufacturing tier 1 (applies to every member)"
---

# M.1.06 Fuel Efficiency

## Description

Once per turn, ignore oil cost for: 1 land attack OR 1 air mission.

## Flavour text

Reduces pressure without removing system

## Dependencies

### Requirement group 1 — required

*dependency of the whole cluster Manufacturing tier 1 (applies to every member)*

- [[R.0.01 Basic Research Facility]]
