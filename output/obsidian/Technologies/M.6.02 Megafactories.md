---
tech_id: "M.6.02"
aliases:
  - "M.6.02"
tags:
  - domain/manufacturing
  - tier/6
  - module/core
  - type/facility
domain_code: "M"
tier: 6
domain: "Manufacturing"
name: "Megafactories"
type: "Facility"
module: "CORE"
category: ""
path:
  - "PRODUCTION"
unit_id:
  - "Mega-factory"
dependencies:
  - group: 1
    mode: "any one"
    alternatives:
      - "M.5.04"
      - "M.5.05"
  - group: 2
    mode: "required"
    alternatives:
      - "M.5.02"
---

# M.6.02 Megafactories

## Description

You are now able to build Megafactories, which have no limit on production capacity (when without damage) and produce 1 free unit per turn. Damage Points = 15 max = 30

## Dependencies

### Requirement group 1 — any one

- [[M.5.04 Mobile factories]]
- [[M.5.05 Industrial Expansion]]

### Requirement group 2 — required

- [[M.5.02 Industrial Mobilization]]
