---
tech_id: "M.4.03"
aliases:
  - "M.4.03"
tags:
  - domain/manufacturing
  - tier/4
  - module/core
  - type/bonus
domain_code: "M"
tier: 4
domain: "Manufacturing"
name: "Mass Production"
type: "Bonus"
module: "CORE"
category: "KEYSTONE"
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
    mode: "any one"
    alternatives:
      - "M.2.01"
      - "M.2.03"
  - group: 2
    mode: "required"
    alternatives:
      - "M.3.01"
---

# M.4.03 Mass Production

## Description

Non-naval unit type costs 1 IPC less.
Optional OIL: Oil derrick/platform cost reduced by 1 IPC

## Dependencies

### Requirement group 1 — any one

- [[M.2.01 Standardized Parts]]
- [[M.2.03 Increased Factory Production]]

### Requirement group 2 — required

- [[M.3.01 Industrial & Logistics Bureau]]
