---
tech_id: "M.5.01"
aliases:
  - "M.5.01"
tags:
  - domain/manufacturing
  - tier/5
  - module/core
  - type/upgrade
domain_code: "M"
tier: 5
domain: "Manufacturing"
name: "Armoured Trains"
type: "Upgrade"
module: "CORE"
category: ""
path:
  - "RAIL"
unit_id:
  - "Rails"
dependencies:
  - group: 1
    mode: "required"
    alternatives:
      - "M.4.01"
  - group: 2
    mode: "required"
    alternatives:
      - "E.4.05"
---

# M.5.01 Armoured Trains

## Description

Railway sections have AAA.

## Dependencies

### Requirement group 1 — required

- [[M.4.01 Strategic Rail Network]]

### Requirement group 2 — required

- [[E.4.05 Heavy Armor Production]]
